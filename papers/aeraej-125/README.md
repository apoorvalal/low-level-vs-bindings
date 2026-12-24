# Are Credit Markets Still Local? Evidence from Bank Branch Closings

Hoai-Luu Q. Nguyen (2019) · [DOI: 10.1257/app.20170543](https://doi.org/10.1257/app.20170543)

[Paper index](../) · [Report](https://lalten.org/pages/low-level-vs-bindings/papers.html#aeraej-125) · [Design and provenance](spec.json) · [Results CSV](results.csv)

## Table 6 · t6_c1_fs_es

**edum_1** (`x0`) · Indexed table value: **0.216** · absolute tolerance: **0.0005**.

```text
num_closings ~ edum_lessm1 + edum_0 + edum_1 + edum_2 + edum_3 + edum_4 + edum_5 + edum_6 + edum_great6 + poptot1999 + poptot2000 + poptot2001 + poptot2002 + poptot2003 + poptot2004 + poptot2005 + poptot2006 + poptot2007 + poptot2008 + poptot2009 + poptot2010 + poptot2011 + poptot2012 + poptot2013 + popdensity1999 + popdensity2000 + popdensity2001 + popdensity2002 + popdensity2003 + popdensity2004 + popdensity2005 + popdensity2006 + popdensity2007 + popdensity2008 + popdensity2009 + popdensity2010 + popdensity2011 + popdensity2012 + popdensity2013 + pminority1999 + pminority2000 + pminority2001 + pminority2002 + pminority2003 + pminority2004 + pminority2005 + pminority2006 + pminority2007 + pminority2008 + pminority2009 + pminority2010 + pminority2011 + pminority2012 + pminority2013 + pcollege1999 + pcollege2000 + pcollege2001 + pcollege2002 + pcollege2003 + pcollege2004 + pcollege2005 + pcollege2006 + pcollege2007 + pcollege2008 + pcollege2009 + pcollege2010 + pcollege2011 + pcollege2012 + pcollege2013 + medincome1999 + medincome2000 + medincome2001 + medincome2002 + medincome2003 + medincome2004 + medincome2005 + medincome2006 + medincome2007 + medincome2008 + medincome2009 + medincome2010 + medincome2011 + medincome2012 + medincome2013 + cont_totalbranches1999 + cont_totalbranches2000 + cont_totalbranches2001 + cont_totalbranches2002 + cont_totalbranches2003 + cont_totalbranches2004 + cont_totalbranches2005 + cont_totalbranches2006 + cont_totalbranches2007 + cont_totalbranches2008 + cont_totalbranches2009 + cont_totalbranches2010 + cont_totalbranches2011 + cont_totalbranches2012 + cont_totalbranches2013 + cont_brgrowth1999 + cont_brgrowth2000 + cont_brgrowth2001 + cont_brgrowth2002 + cont_brgrowth2003 + cont_brgrowth2004 + cont_brgrowth2005 + cont_brgrowth2006 + cont_brgrowth2007 + cont_brgrowth2008 + cont_brgrowth2009 + cont_brgrowth2010 + cont_brgrowth2011 + cont_brgrowth2012 + cont_brgrowth2013 | indivID + group_timeID
```

51,600 design rows from 51,600 source observations; the reference lists 51,285 observations. Regressor columns: 109. Fixed-effect dimensions: 2. Unit weights.

Total population and density each enter interacted with all years. Their sums are unit constants, so the 2013 interaction of each is absorbed into the individual effects. The indexed sample is 51,285 versus 51,600 fitted rows. This is a coefficient comparison only.

Source: DiD Replication Library, aeraej-125, Table 6 · t6_c1_fs_es; archived headline value.

Separate numerical reference: `0.216452380688635` (see `source_error` in the CSV).

## Coefficients and runtimes

6/6 estimates fall within tolerance. The range across methods is 4.77e-14.
The fastest median fit was PyFixest at 121.1419 ms.

| Implementation (source) | Estimate | Absolute error | Hit | Fit (ms) | Three timed fits (ms) | Read (ms) |
|:--|--:|--:|:--:|--:|--:|--:|
| [Statsmodels](fit_statsmodels.py) | 0.216452380689 | 0.00045238 | yes | 299.780750 | 298.198000 / 299.875583 / 299.780750 | 37.285791 |
| [PyFixest](fit_pyfixest.py) | 0.216452380689 | 0.00045238 | yes | **121.141875** | 121.141875 / 120.456750 / 125.036125 | 42.999875 |
| [Crabbymetrics](fit_crabbymetrics.py) | 0.216452380689 | 0.00045238 | yes | 7197.073333 | 7157.031458 / 7210.119208 / 7197.073333 | 38.214000 |
| [Native Rust](main.rs) | 0.216452380689 | 0.00045238 | yes | 241.364458 | 241.102541 / 242.724292 / 241.364458 | 106.975917 |
| [PyEnsmallen](fit_pyensmallen.py) | 0.216452380689 | 0.00045238 | yes | 222.695791 | 221.206250 / 222.695791 / 223.081708 | 42.084500 |
| [Native C++](main.cpp) | 0.216452380689 | 0.00045238 | yes | 295.040458 | 294.948375 / 295.040458 / 295.277000 | 102.945042 |

Fit is the median of three runs after one warm-up. Reading the prepared CSV was timed separately.
[Full precision and the input fingerprint](results.csv) · [Measurement protocol](../../#measurement-protocol)

## Reproduce this coefficient

[R exporter](../../extract.R) · requires the original trusted source frame and captured model. See [setup and data access](../../#setup) before running these commands at the repository root.

```sh
Rscript extract.R 125
.venv/bin/python tools/run.py aeraej-125
```

The runner checks `private/inputs/aeraej-125.csv` against its SHA-256, then builds and
executes the source files in this directory. Use `--engine pyfixest` to run
only the fastest implementation from the archived measurement.

Input SHA-256: `f4f5c6f2e7215ca1c60501fd58f482b65865ee2007aa26b62121d3edc4d99e69`
