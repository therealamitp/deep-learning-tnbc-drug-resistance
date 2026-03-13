# SRP114962 integration notes

## Current status

The local phyddle K80 project in this folder runs end-to-end on simulated data with:

- `phyddle` 0.2.2
- `RevBayes` 1.3.2 for macOS arm64

## Why SRP114962 is not plugged in yet

The study accession `SRP114962` points to an SRA study, not to a phyddle-ready phylogenetic dataset.

On 2026-03-11, an NCBI `esearch` query for `SRP114962` in the SRA database returned `Count=6633`, which indicates a large collection of records rather than a single aligned matrix/tree pair.

phyddle does not ingest raw SRA runs directly. For empirical estimation it expects preprocessed files with shared stems:

- `empirical/<prefix>.<idx>.tre`
- `empirical/<prefix>.<idx>.dat.nex`
- optional `empirical/<prefix>.<idx>.labels.csv`

## What must happen upstream

1. Select the exact subset of SRP114962 runs relevant to the resistance question.
2. Build or recover aligned sequences or discrete-state character matrices from those runs.
3. Infer a rooted phylogeny for each sample set.
4. Export the alignment as Nexus and the tree as Newick.
5. Add known empirical covariates to `labels.csv` if needed.
6. Train on simulations that match the empirical process you actually care about.
7. Run phyddle formatting and estimation on the empirical files.

## Model mismatch to resolve

The K80 project in this folder estimates:

- `mu`
- `kappa`

It does not estimate:

- raw topology from sequencing reads
- resistance/non-resistance transition rates
- within-state or between-state lambda values

If your real endpoint is resistance-state accumulation over time, the next model should replace the K80 simulator with a trait-transition or SSE-style simulator and expose the relevant rates in `param_est`.
