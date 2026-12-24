# Run from this directory, with R_LIBS=../.Rlib. No archived coefficients
# or residuals enter the model matrix, including in the event-study cases.
library(fixest)
library(data.table)
library(jsonlite)
setDTthreads(1)
dir.create("private/inputs", recursive=TRUE, showWarnings=FALSE)
terms_by_id <- c("5"="aj_ap","7"="treatment:post","10"="post_protestant_1546",
 "11"="POLICY","12"="did","13"="pctundw13post20","14"="DD","19"="a1a2",
 "28"="newbdaftersoviet","31"="or_orshock","33"="inter1","34"="treat_2012e",
 "35"="catconvpolicy","36"="statefip_f2:post_f1","38"="interact_post_treatment_treated",
 "39"="implantXafter1990","42"="ind_telegraph","48"="ca","56"="treat","57"="dd_treatment",
 "59"="fpsb_auction","63"="not_death_punishable","64"="liveXafter_birth",
 "74"="treatment.m","78"="kanu_power","82"="dummyCPAengland","86"="F_indmat_MCF",
 "87"="posttreat","97"="EFMS_Labour","104"="treatment","105"="public_defender",
 "106"="post","110"="t15000","112"="vit","113"="treat_x_year","114"="after_case_treated",
 "120"="postwres","122"="grant_farm_1348","125"="edum_1","145"="post::1:treatmentmcd_rd2",
 "147"="post_consip","150"="interaction1","152"="treat25_after","155"="post_M",
 "158"="post1930_connected","161"="pmat","164"="IPOyear::15","166"="bypost06",
 "167"="postXhigh","172"="closed_regime2","174"="pubxxq_upm","181"="recipL",
 "199"="streat","224"="IyeaXset_1940","231"="did1::5","243"="chefLieuFinal",
 "299"="state","366"="LR::1:firstson","390"="post92","392"="PowerCapital",
 "403"="liqonsun","420"="eu_10_post","451"="USinfluence","455"="divested",
 "456"="fp_on2","476"="tr_ano2004","512"="d_pos_gift","514"="local_city",
 "544"="pos_letter","603"="receive_shock_resp_150","606"="tllastterm")
export_one <- function(i){
  id <- paste0('aeraej-',i)
  p <- Sys.glob(paste0('../analyses/new-library/tranche*/',id,'/source.rds'))
  stopifnot(length(p)==1L)
  cap <- readRDS(p); m <- cap$fit
  if(i=="13") m <- feols(q~pctundw13post20+pctundw13trend+lLassets+surplus3 | RRid+year,cap$data)
  if(i=="57"){
    m <- lm(at_work~twoplus_kids+eitc_expand+dd_treatment,data=cap$data)
    stopifnot(nobs(m)==82907,round(sum(coef(m)[1:2]),3)==0.580)
  }
  if(i=="420") m <- feols(ln_total_all~eu_10_post+eu_es_post+ln_rgdp+ln_def+ln_ex | country+year,cap$data)
  n <- nobs(m)
  stopifnot(!length(m$offset),!length(m$slope_flag),!isTRUE(m$iv), !inherits(m,'glm'))
  if(inherits(m,'fixest')){
    m$data <- cap$data
    X <- model.matrix(m,type='rhs',collin.rm=TRUE)
    Y <- model.matrix(m,type='lhs')
    F <- m$fixef_id
  } else {
    stopifnot(inherits(m,'lm'))
    X <- model.matrix(m); Y <- model.response(model.frame(m)); F <- list()
  }
  b <- coef(m); term <- terms_by_id[[i]]
  cols <- c(term,setdiff(names(b)[is.finite(b)],term))
  # In Davis–Wolfram, age in days = date - commissioning date.
  # Its linear term lies exactly in the reactor/date indicator span.
  if(i=="38"){
    stopifnot(all(X[,"post_treatment"] == rowSums(X[,paste0("year::",2013:2017)])))
    cols <- setdiff(cols,"post_treatment")
  }
  if(i=="56"){
    years <- paste0("td_",1877:1939)
    stopifnot(all(years %in% cols),all(rowSums(X[,years])==1),
              all(X[,years] %in% c(0,1)))
    F[["grant_year"]] <- max.col(X[,years],ties.method="first")
    cols <- setdiff(cols,years)
  }
  if(i=="125"){
    for(stub in c("poptot","popdensity")){
      totals <- rowSums(X[,paste0(stub,1999:2013)])
      unit <- F[["indivID"]]
      stopifnot(max(abs(totals-totals[match(unit,unit)]))<1e-8)
    }
    cols <- setdiff(cols,c("poptot2013","popdensity2013"))
  }
  if(i=="455") cols <- setdiff(cols,"age")
  stopifnot(is.finite(b[[term]]), length(Y)==n, nrow(X)==n, all(cols %in% colnames(X)))
  w <- m$weights; if(is.null(w)) w <- rep(1,n)
  stopifnot(length(w)==n,all(w>0),all(is.finite(w)),all(is.finite(Y)))
  out <- data.table(y=as.double(Y),w=as.double(w))
  for(j in seq_along(F)) set(out,j=paste0('f',j-1),value=match(F[[j]],unique(F[[j]]))-1L)
  for(j in seq_along(cols)){
    z <- as.double(X[,cols[j]])
    stopifnot(all(is.finite(z)));set(out,j=paste0('x',j-1),value=z)
  }
  fwrite(out,paste0('private/inputs/',id,'.csv'),quote=FALSE,nThread=1)
  write_json(list(id=id,n=n,term=term,reference=unname(b[[term]]),columns=as.list(cols),
                  effects=as.list(names(F)),weighted=any(w!=1)),
             paste0('private/',id,'.json'),auto_unbox=TRUE,digits=NA)
  message(id,' ',n,' x ',length(cols),' + ',length(F),' FE; ',term,': ',signif(b[[term]],8))
}
ids <- commandArgs(TRUE)
if(!length(ids)) ids <- setdiff(names(terms_by_id),c('28','42','48','113'))
sizes <- sapply(ids,function(i) file.size(Sys.glob(paste0('../analyses/new-library/tranche*/aeraej-',i,'/source.rds'))))
for(i in ids[order(sizes)]) {
  tryCatch(export_one(i),error=function(e) message("ERROR ",i,": ",conditionMessage(e)))
  if(as.numeric(sizes[[i]])>3e7) gc()
}
