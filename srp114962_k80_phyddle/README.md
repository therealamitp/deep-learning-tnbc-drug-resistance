# phyddle K80 workspace for SRP114962

This workspace installs the documented `phyddle` + `RevBayes` K80 example in a form that runs locally on this machine.

## What this project does now

- Uses `phyddle` 0.2.2 from the existing `pipx` install.
- Uses the official RevBayes `v1.3.2` macOS arm64 binary unpacked under `/Users/ircmaclab/Desktop/amit/tools/revbayes-v1.3.2`.
- Runs a reduced-size version of the documented `mol_revbayes` K80 substitution example.
- Trains a network to estimate `mu` and `kappa` from simulated trees plus nucleotide characters, with `sample_frac` treated as known auxiliary input.
- Adapts the older phyddle example to the current RevBayes CLI by passing positional script arguments directly instead of the legacy `--args` pattern.
- Wraps RevBayes output with a small local postprocessor because phyddle 0.2.2 currently drops the first taxon label when formatting character matrices.

## Important model mismatch

The K80 example is a nucleotide substitution model. It does **not** directly estimate:

- tree topology from raw reads
- "between" and "within" lambda rates
- resistance -> non-resistance transition rates over time

For `SRP114962`, phyddle can only be used after you convert the study into phylogenetic inputs such as:

- a rooted tree per dataset (`.tre`)
- an aligned discrete character matrix in Nexus format (`.dat.nex`)
- optional known covariates in `.labels.csv`

If your real target is resistance-state transition or state-dependent lambda estimation, the simulator and `param_est` block need to be replaced with a trait-evolution or SSE-style model rather than K80 alone.

## Run the local K80 quickstart

From this directory:

```bash
phyddle -c config.py
```

This config runs:

- `S`: simulate training data with RevBayes
- `F`: format tensors for phyddle
- `T`: train a small CPU-only network

Outputs are written under:

- `simulate/`
- `format/`
- `train/`
- `log/`

## Scale it up

For a larger training job, increase the following settings in [config.py](/Users/ircmaclab/Desktop/amit/srp114962_k80_phyddle/config.py):

- `end_idx`
- `num_epochs`
- `use_parallel`
- `num_proc`

You should keep `use_cuda = "F"` on this machine unless you move the project to an Nvidia CUDA host.

## Converting SRP114962 into empirical phyddle input

`SRP114962` is an SRA study page, not a ready-to-train phyddle dataset. The raw study records need an upstream workflow first:

1. Download the relevant subset of runs and metadata from the study.
2. Perform alignment / variant calling / sequence reconstruction outside phyddle.
3. Build a rooted tree for each sample set you want to analyze.
4. Export each aligned character matrix as `empirical/<prefix>.<idx>.dat.nex`.
5. Export each matching tree as `empirical/<prefix>.<idx>.tre`.
6. Export any known empirical covariates as `empirical/<prefix>.<idx>.labels.csv`.
7. After a network is trained, switch `step` to include `E` and place the empirical files in `empirical/`.

The phyddle formatter expects the empirical filenames to share the same `<prefix>.<idx>` stem.
