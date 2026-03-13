# phyddle resistance-state SSE workspace for SRP114962

This workspace replaces the K80 example with a binary-state MuSSE / BiSSE-style simulation that is closer to your resistance question.

## What this model estimates

The simulated training labels are:

- `log10_lambda_nonres`
- `log10_lambda_res`
- `log10_q01`
- `log10_q10`

Interpretation:

- state `0` = non-resistant
- state `1` = resistant
- `lambda_nonres` and `lambda_res` are within-state lineage birth rates
- `q01` and `q10` are between-state transition rates

This simulator keeps a shared extinction rate fixed to simplify the first-pass model.

## Implementation choices

- The simulator uses the official phyddle binary SSE pattern in R with `castor::simulate_dsse`.
- phyddle uses `char_format = "csv"` because the installed phyddle `0.2.2` handles binary CSV character data cleanly.
- This first-pass workspace favors a stable working binary SSE simulator over a more complex RevBayes reimplementation.

## Run it

From this directory:

```bash
phyddle -c config.py
```

That runs:

- `S`: simulate binary resistance-state datasets
- `F`: format phyddle tensors
- `T`: train a small CPU-only network

Once you have empirical files in `empirical/`, use:

```bash
phyddle -c config_empirical.py
```

That template expects:

- `empirical/KTN102_first_pass.0.tre`
- `empirical/KTN102_first_pass.0.dat.csv`
- optional `empirical/KTN102_first_pass.0.labels.csv`

Outputs appear under:

- `simulate/`
- `format/`
- `train/`
- `log/`

## SRP114962 subset for first conversion pass

The first-pass empirical subset is patient `KTN102` from study `SRP114962` / `PRJNA396019`, titled `Adaptive and Acquired Evolution in Response to Chemotherapy in Triple-Negative Breast Cancer`.

The subset is defined as:

- 64 `KTN1020cells*` single-cell RNA runs labeled `0_non_resistant`
- 64 `KTN102OPcells*` single-cell RNA runs labeled `1_resistant`
- bulk WXS support runs `KTN1020`, `KTN102OP`, and `KTN102Blood`

Why this subset:

- it stays within `tree_width = 128`
- it gives a matched pre-treatment vs post-chemotherapy binary state contrast
- it keeps the first empirical tree to a single patient cohort instead of mixing patients

The generated manifests are in:

- `data/ktn102_first_pass_cells.tsv`
- `data/ktn102_bulk_support.tsv`
- `data/ktn102_first_pass_manifest.tsv`

## Expected empirical phyddle input for this workspace

For this binary-state workspace, use:

- `empirical/<prefix>.<idx>.tre`
- `empirical/<prefix>.<idx>.dat.csv`
- optional `empirical/<prefix>.<idx>.labels.csv`

For the KTN102 first pass, the intended final empirical pair is one rooted tree with 128 selected cells and one matching binary trait CSV.

## Upstream conversion plan

1. Use `KTN1020`, `KTN102OP`, and `KTN102Blood` bulk WXS to define a patient-specific variant set and matched-normal filter.
2. Restrict single-cell conversion to the 128 selected `KTN102` RNA runs in `data/ktn102_first_pass_cells.tsv`.
3. Build one rooted tree across those selected cells using your chosen lineage reconstruction method.
4. Encode the resistance state per selected cell as a binary character matrix in phyddle CSV format.
5. After a real empirical tree and trait matrix exist, switch `step` to include `E` and run phyddle estimation.
