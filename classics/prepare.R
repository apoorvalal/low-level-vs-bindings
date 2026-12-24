# Run from classics/ with R_LIBS=../../.Rlib Rscript prepare.R
# Fixed paper targets were transcribed from the named article versions. The
# extra R fits below are independent numerical checks, not published estimates.
options(stringsAsFactors = FALSE, digits = 17)
data.table::setDTthreads(1)
path <- "../private/inputs"
dir.create(path, showWarnings=FALSE, recursive=TRUE)
manifest <- list()

# Public data files, never code. Verify each archive before parsing it.
fetch <- function(url, sha, name = NULL) {
    dest <- tempfile(tmpdir=Sys.getenv("CLASSIC_TMP",tempdir()))
    on.exit(unlink(dest))
    download.file(url, dest, quiet=TRUE, mode="wb")
    seen <- substr(system2("shasum", c("-a","256",shQuote(dest)), stdout=TRUE), 1,64)
    stopifnot(identical(seen,sha))
    if (is.null(name)) return(as.data.frame(haven::read_dta(dest)))
    e <- new.env(parent=emptyenv())
    stopifnot(name %in% load(dest, envir=e))
    as.data.frame(e[[name]])
}

paper <- function(id, title, authors, year, doi, spec, term, published, source, notes,
                  formula, d, model, n, fe=character(), w=rep(1,nrow(d))) {
    # Estimate independent QR reference with explicit FE dummies, on exactly
    # the same sample as the six runners. Move the first slope into x0.
    id <- paste0("cls-",id)
    mf <- model.frame(model, data=d, na.action=na.pass)
    x <- model.matrix(model,mf)
    keep <- complete.cases(mf) & complete.cases(w)
    if (length(fe)) keep <- keep & complete.cases(d[fe])
    stopifnot(sum(keep)==n)
    out <- data.frame(y=as.numeric(model.response(mf)[keep]), w=w[keep])
    x <- x[keep, ,drop=FALSE]
    x <- cbind(x[,-1,drop=FALSE], x[,1,drop=FALSE])
    check <- x
    if(length(fe)) {
        x <- x[,-ncol(x),drop=FALSE]
        for(j in seq_along(fe)) {
            f <- factor(d[[fe[j]]][keep])
            out[[paste0("f",j-1)]] <- as.integer(f)-1
            check <- cbind(check,model.matrix(~f)[,-1,drop=FALSE])
        }
    }
    ref <- lm.wfit(check,out$y,out$w)
    stopifnot(ref$rank==ncol(check),all(out$w>0),all(is.finite(as.matrix(out))),
              all(is.finite(x)))
    colnames(x) <- paste0("x",seq_len(ncol(x))-1)
    data.table::fwrite(cbind(out,x),file.path(path,paste0(id,".csv")),quote=FALSE)
    b <- unname(ref$coefficients[1])
    manifest[[length(manifest)+1L]] <<- list(
        id=id,title=title,doi=doi,authors=authors,year=year,term=term,spec=spec,
        formula=formula,n=n,source_n=n,reference=b,published=published,source=source,
        notes=notes)
    cat(sprintf("%s: n=%d | R QR %.12g | printed %s\n",id,n,b,published))
}

data("card",package="wooldridge")
paper("card93","Using Geographic Variation in College Proximity to Estimate the Return to Schooling",
      "David Card",1993,"10.3386/w4483","Table 2, column (1)","Education","0.074",
      "NBER Working Paper 4483, Table 2, row 1. https://davidcard.berkeley.edu/papers/geo_var_schooling.pdf",
      "wooldridge::card. NLS young men, 1976. OLS column before the IV estimates.",
      "lwage ~ educ + exper + I(expersq / 100) + black + south + smsa",
      card,lwage~educ+exper+I(expersq/100)+black+south+smsa,3010)

data("injury",package="wooldridge")
paper("mvd95","Workers’ Compensation and Injury Duration: Evidence from a Natural Experiment",
      "Bruce D. Meyer; W. Kip Viscusi; David Durbin",1995,"",
      "Table 4, column (7), Kentucky, mean of log duration","High earnings × post","0.19",
      "American Economic Review 85, p. 331, Table 4. https://voices.uchicago.edu/brucemeyer/files/2019/11/MeyerViscusiDurbinAER1995.pdf",
      "wooldridge::injury, Kentucky only. The interaction recovers the unadjusted two-by-two difference in differences.",
      "ldurat ~ afhigh | highearn + afchnge",subset(injury,ky==1),ldurat~afhigh,
      5626,c("highearn","afchnge"))

data("Produc",package="plm")
paper("munnell90","How Does Public Infrastructure Affect Regional Economic Performance?",
      "Alicia H. Munnell",1990,"","Table 5, equation (3), public capital","log public capital",".15",
      "Federal Reserve Bank of Boston, Conference Series 34, p. 77, Table 5. https://www.bostonfed.org/economic/conf/conf34/conf34c.pdf",
      "plm::Produc, 48 states over 1970–86. Pooled unrestricted regression. The archive estimate narrowly exceeds the rounding interval for the printed coefficient.",
      "log(gsp) ~ log(pcap) + log(pc) + log(emp) + unemp",Produc,
      log(gsp)~log(pcap)+log(pc)+log(emp)+unemp,816)

divorce <- fetch("https://raw.githubusercontent.com/cran/bacondecomp/master/data/divorce.rda",
    "59ab3530a8229905c9f737c6b9bfbf1d78f56afc6c1a8123d74a39ac490f98b1","divorce")
women <- subset(divorce,sex==2)
women$event <- factor(ifelse(women$chyears<0,-1,women$chyears))
paper("sw06","Bargaining in the Shadow of the Law: Divorce Laws and Family Distress",
      "Betsey Stevenson; Justin Wolfers",2006,"10.1093/qje/121.1.267",
      "Table I, column (1f), year of change","Reform year (percent)","1.6",
      "Quarterly Journal of Economics 121, Table I, first row. https://users.nber.org/~jwolfers/papers/bargaining_in_the_shadow_of_the_law.pdf",
      "bacondecomp::divorce, women, 1964–96. The suicide rate is scaled by its unweighted mean and multiplied by 100. Include reform year, two-year exposure bins and a 19+ bin; omit pre-reform periods.",
      "100 × suicrt ~ factor(event) | st + year",women,I(100*suicrt)~event,
      1683,c("st","year"))

data("california_prop99",package="synthdid")
paper("sdid21","Synthetic Difference-in-Differences",
      "Dmitry Arkhangelsky; Susan Athey; David A. Hirshberg; Guido W. Imbens; Stefan Wager",
      2021,"10.1257/aer.20190159","Table 1, DID column","Proposition 99","-27.3",
      "July 2021 manuscript, Table 1, California cigarette sales. https://arxiv.org/pdf/1812.09970v4",
      "synthdid::california_prop99, 39 states, 1970–2000. Ordinary DiD comparator, 1989–2000 treated.",
      "PacksPerCapita ~ treated | State + Year",california_prop99,
      PacksPerCapita~treated,1209,c("State","Year"))

jsonlite::write_json(manifest, "manifest.json", pretty=TRUE, auto_unbox=TRUE,digits=NA)
