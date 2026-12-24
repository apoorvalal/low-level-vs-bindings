use super::*;
use std::fmt::Write;

fn panel(fe: bool) -> Table {
    let mut csv = if fe {
        "y,w,f0,f1,x0,x1\n"
    } else {
        "y,w,x0,x1,x2\n"
    }
    .to_owned();
    for i in 0_i64..3 {
        for j in 0_i64..4 {
            let x = ((2 * i + 3 * j).pow(2) + 1) % 7;
            let z = (5 * i + j * j + i * j) % 5;
            let y = 3 * x - 2 * z + 20 * i + 2 * j + ((i + 1) * (j + 1)) % 3;
            let w = (3 * i + j) % 4 + 1;
            if fe {
                writeln!(csv, "{y},{w},{},{},{x},{z}", i - 20, 10_000_000_000_000 + j).unwrap();
            } else {
                writeln!(csv, "{y},{w},{x},{z},1").unwrap();
            }
        }
    }
    read_table(csv.as_bytes()).unwrap()
}

// Exact rational elimination of the explicit weighted dummy-variable equations,
// columns [x,z,1(i=0),1(i=1),1(i=2),1(j=0),1(j=1),1(j=2)] or [x,z,1].
#[test]
fn weighted_two_way() {
    let beta = fit(&panel(true)).unwrap();
    assert!((beta - 25_992_595.0 / 8_472_482.0).abs() < 1e-12);
}

#[test]
fn explicit_constant() {
    let beta = fit(&panel(false)).unwrap();
    assert!((beta + 68_504.0 / 71_719.0).abs() < 1e-12);
}

#[test]
fn no_implicit_constant() {
    let d = read_table(&b"y,w,x0\n2,1,1\n3,1,2\n"[..]).unwrap();
    assert!((fit(&d).unwrap() - 1.6).abs() < 1e-12);
}

#[test]
fn reject_invalid_designs() {
    for data in [
        "y,w,x0\n2,0,1\n",
        "y,w,x0\nNaN,1,1\n",
        "y,w,f0,x0\n2,1,4.5,1\n",
        "y,w,x1\n2,1,1\n",
        "y,w\n2,1\n",
        "y,w,x0\n",
    ] {
        assert!(read_table(data.as_bytes()).is_err(), "{data}");
    }
    let d = read_table(&b"y,w,f0,x0\n1,1,7,1\n3,1,7,1\n"[..]).unwrap();
    assert!(fit(&d).is_err());
}
