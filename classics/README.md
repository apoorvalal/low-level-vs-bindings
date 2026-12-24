# Published linear estimates from public datasets

Run from this directory with `R_LIBS=../../.Rlib Rscript prepare.R`. The script
writes numeric inputs under `../private/inputs/` and the citation manifest
in this directory. No paper PDFs or
individual-level observations are distributed here.

Each `published` value was read from the paper linked under `source`. Its
decimal precision is retained. Each `reference` is a separate R weighted QR
fit with explicit dummies.
References are checks of model implementation, not extra published digits.

The first five candidates cover these distinct estimands:

* Card (1993): OLS schooling slope in the author's NBER Working Paper 4483,
  Table 2(1), rather than a college-proximity IV estimate.
* Meyer, Viscusi and Durbin (1995): Kentucky's change in mean log injury
  duration for high earners relative to low earners, Table 4(7).
* Munnell (1990): the unrestricted pooled log public capital coefficient,
  Table 5, regression 3. The public-data estimate 0.155007 is slightly
  outside the two-decimal rounding interval for the printed .15.
* Stevenson and Wolfers (2006): reform-year coefficient for women in
  Table I(1f). The outcome is the rate divided by its unweighted mean
  times 100. The event-time categories are those in the replication data:
  reform year, nine two-year bins and 19+ years. Earlier periods form
  the baseline; include state and year effects.
* Arkhangelsky et al. (2021): the ordinary DiD comparison column in
  Table 1, using the 39-state annual panel with California treated from
  1989. The synthetic estimator is not this column's estimand.

Tested R packages: wooldridge 1.4-7, plm 2.6-7, synthdid 0.0.9,
sandwich 3.1-1, haven 2.5.5, jsonlite 2.0.0 and data.table 1.17.4.
The `shasum` utility checks downloads against the SHA-256 values in the
script before parsing the data. Each temporary download is discarded.
