#!/usr/bin/env Rscript

library(castor)
library(ape)

options(warn = -1)

args <- commandArgs(trailingOnly = TRUE)
out_path <- args[1]
out_prefix <- args[2]
start_idx <- as.numeric(args[3])
batch_size <- as.numeric(args[4])
rep_idx <- start_idx:(start_idx + batch_size - 1)
num_rep <- length(rep_idx)

num_states <- 2
tree_width <- 128
label_names <- c(
  "log10_lambda_nonres",
  "log10_lambda_res",
  "log10_q01",
  "log10_q10",
  "log10_sample_frac"
)

tmp_fn <- paste0(out_path, "/", out_prefix, ".", rep_idx)
phy_fn <- paste0(tmp_fn, ".tre")
dat_fn <- paste0(tmp_fn, ".dat.csv")
lbl_fn <- paste0(tmp_fn, ".labels.csv")

for (i in 1:num_rep) {
  set.seed(rep_idx[i])

  num_taxa <- 0
  while (num_taxa < 20) {
    max_taxa <- round(runif(1, 20, 300))
    max_time <- runif(1, 1, 20)
    sample_frac <- min(1.0, tree_width / max_taxa)
    log10_sample_frac <- log10(sample_frac)

    lambda_nonres <- 10 ^ runif(1, -1.3, 0.0)
    lambda_res <- 10 ^ runif(1, -1.3, 0.0)
    q01 <- 10 ^ runif(1, -2.3, -0.3)
    q10 <- 10 ^ runif(1, -2.3, -0.3)
    start_state <- sample(1:2, size = 1)

    Q <- matrix(c(-q01, q01, q10, -q10), nrow = 2, byrow = TRUE)
    parameters <- list(
      birth_rates = c(lambda_nonres, lambda_res),
      death_rates = c(0.02, 0.02),
      transition_matrix_A = Q
    )

    res_sim <- simulate_dsse(
      Nstates = num_states,
      parameters = parameters,
      start_state = start_state,
      sampling_fractions = sample_frac,
      max_extant_tips = max_taxa,
      max_time = max_time,
      include_labels = TRUE,
      no_full_extinction = TRUE
    )

    num_taxa <- length(res_sim$tree$tip.label)
  }

  tree_sim <- res_sim$tree
  write.tree(tree_sim, file = phy_fn[i])

  state_sim <- res_sim$tip_states - 1
  df_state <- data.frame(taxa = tree_sim$tip.label, data = state_sim)
  write.csv(df_state, file = dat_fn[i], row.names = FALSE, quote = FALSE)

  label_sim <- c(
    log10(lambda_nonres),
    log10(lambda_res),
    log10(q01),
    log10(q10),
    log10_sample_frac
  )
  names(label_sim) <- label_names
  df_label <- data.frame(t(label_sim))
  write.csv(df_label, file = lbl_fn[i], row.names = FALSE, quote = FALSE)
}

quit()
