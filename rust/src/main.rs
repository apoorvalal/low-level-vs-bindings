//! Coefficient on x0, conditional on all other x columns and categorical effects.
use anyhow::{Context, Result, ensure};
use linfa::{DatasetBase, traits::Fit};
use linfa_linear::LinearRegression;
use ndarray::{Array1, Array2, ShapeBuilder, Zip};
use serde_json::json;
use std::{collections::HashMap, env, io::Read, time::Instant};
use within::{Effect, LsmrOptions, Solver};

struct Table {
    columns: Vec<Vec<f64>>, // y, x0, x1, ...
    weights: Vec<f64>,
    factors: Vec<Vec<u32>>,
}

fn label(s: &str) -> Result<i64> {
    if let Ok(k) = s.parse::<i64>() {
        return Ok(k);
    }
    // Some CSV writers serialize an integer ID as, for example, "12.0".
    let k: f64 = s.parse()?;
    ensure!(
        k.fract() == 0.0 && k.abs() < 2_f64.powi(53),
        "bad group label {s}"
    );
    Ok(k as i64)
}

fn read_table(input: impl Read) -> Result<Table> {
    let mut csv = csv::ReaderBuilder::new()
        .trim(csv::Trim::All)
        .from_reader(input);
    let header = csv.headers()?;
    let nf = header
        .iter()
        .skip(2)
        .take_while(|s| s.starts_with('f'))
        .count();
    let nx = header.len().saturating_sub(nf + 2);
    let expected = ["y".to_owned(), "w".to_owned()]
        .into_iter()
        .chain((0..nf).map(|j| format!("f{j}")))
        .chain((0..nx).map(|j| format!("x{j}")));
    ensure!(
        nx > 0 && header.iter().eq(expected),
        "expected y,w,[f0,...,]x0,...; got {header:?}"
    );

    let mut weights = Vec::new();
    let mut factors = vec![Vec::new(); nf];
    let mut codes = vec![HashMap::new(); nf];
    let mut columns = vec![Vec::new(); nx + 1];
    let mut row = csv::StringRecord::new();
    while csv.read_record(&mut row)? {
        let line = weights.len() + 2;
        let number = |j: usize| -> Result<f64> {
            let v: f64 = row[j]
                .parse()
                .with_context(|| format!("row {line}, field {}", j + 1))?;
            ensure!(
                v.is_finite(),
                "non-finite value in row {line}, field {}",
                j + 1
            );
            Ok(v)
        };
        let w = number(1)?;
        ensure!(w > 0.0, "nonpositive weight in row {line}");
        weights.push(w);
        columns[0].push(number(0)?);
        for (j, map) in codes.iter_mut().enumerate() {
            let id = label(&row[j + 2]).with_context(|| format!("row {line}, f{j}"))?;
            let next = u32::try_from(map.len())?;
            factors[j].push(*map.entry(id).or_insert(next));
        }
        for (j, x) in columns[1..].iter_mut().enumerate() {
            x.push(number(nf + 2 + j)?);
        }
    }
    ensure!(weights.len() >= nx, "fewer observations than regressors");
    Ok(Table {
        columns,
        weights,
        factors,
    })
}

fn fit(data: &Table) -> Result<f64> {
    let n = data.weights.len();
    let p = data.columns.len() - 1;
    let total: f64 = data.weights.iter().sum();
    ensure!(total.is_finite(), "weight sum overflow");
    let sqrt_w = Array1::from_iter(data.weights.iter().map(|w| w.sqrt()));
    let effects = data
        .factors
        .iter()
        .map(|f| Effect::new(f, true, []))
        .collect::<Result<Vec<_>, _>>()?;
    let solver = if effects.is_empty() {
        None
    } else {
        Some(Solver::new(effects, Some(&data.weights), None)?)
    };
    let options = LsmrOptions {
        tol: 1e-12,
        maxiter: 10_000,
        ..Default::default()
    };

    // Reuse the FE solver across RHSs *within* a fit. Process columns one at a
    // time to bound peak storage on wide panels, preserving caller row order.
    let mut z = Array2::<f64>::zeros((n, p + 1).f());
    let mut scales = Vec::with_capacity(p + 1);
    for (j, (raw, mut col)) in data.columns.iter().zip(z.columns_mut()).enumerate() {
        if let Some(solver) = &solver {
            let r = solver.solve(raw, &options)?;
            ensure!(
                r.converged,
                "within: column {j} failed after {} iterations; residual {}",
                r.iterations,
                r.residual
            );
            col.as_slice_mut().unwrap().copy_from_slice(&r.demeaned);
        } else {
            col.as_slice_mut().unwrap().copy_from_slice(raw);
        }
        // within returns unweighted residuals even when W is supplied.
        Zip::from(&mut col).and(&sqrt_w).for_each(|v, &s| *v *= s);
        let rms = (col.dot(&col) / total).sqrt();
        ensure!(rms.is_finite(), "invalid column scale for column {j}");
        if j > 0 {
            let raw_rms = (raw
                .iter()
                .zip(&data.weights)
                .map(|(a, w)| a * a * w)
                .sum::<f64>()
                / total)
                .sqrt();
            ensure!(rms > 1e-12 * raw_rms, "zero or absorbed column x{}", j - 1);
        }
        let scale = if rms == 0.0 { 1.0 } else { rms };
        col /= scale;
        scales.push(scale);
    }
    if let Some(s) = solver
        && !s.warnings().is_empty()
    {
        eprintln!("within: {:?}", s.warnings());
    }

    // Linfa's default non-BLAS least-squares implementation uses QR.
    let (y, x) = z.view().split_at(ndarray::Axis(1), 1);
    let ds = DatasetBase::new(x, y.column(0));
    let model = LinearRegression::new().with_intercept(false).fit(&ds)?;
    let beta = model.params()[0] * scales[0] / scales[1];
    ensure!(
        beta.is_finite() && model.params().iter().all(|b| b.is_finite()),
        "non-finite coefficient"
    );
    Ok(beta)
}

fn elapsed_ms(start: Instant) -> f64 {
    start.elapsed().as_secs_f64() * 1_000.0
}

fn main() -> Result<()> {
    let args: Vec<_> = env::args().collect();
    ensure!(args.len() == 3, "usage: bench-rust CSV_PATH REPS");
    let reps: usize = args[2].parse()?;
    ensure!(reps > 0, "REPS must be positive");
    let pool = rayon::ThreadPoolBuilder::new().num_threads(1).build()?;
    let start = Instant::now();
    let data = read_table(std::fs::File::open(&args[1])?)?;
    let read_ms = elapsed_ms(start);
    pool.install(|| -> Result<()> {
        let warm = fit(&data)?;
        let mut fit_ms = Vec::with_capacity(reps);
        let mut beta = warm;
        for _ in 0..reps {
            let start = Instant::now();
            beta = fit(&data)?;
            fit_ms.push(elapsed_ms(start));
            ensure!(
                (beta - warm).abs() <= 1e-10 * (1.0 + warm.abs()),
                "inconsistent repeated estimates"
            );
        }
        println!(
            "{}",
            json!({"beta":beta, "read_ms":read_ms, "fit_ms":fit_ms})
        );
        Ok(())
    })
}

#[cfg(test)]
mod tests;
