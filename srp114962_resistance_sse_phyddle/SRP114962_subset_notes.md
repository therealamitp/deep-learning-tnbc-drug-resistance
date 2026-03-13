# SRP114962 first-pass subset notes

The `SRP114962` metadata available through ENA shows this study is `PRJNA396019`, `Adaptive and Acquired Evolution in Response to Chemotherapy in Triple-Negative Breast Cancer`.

For a first resistance/non-resistance phylogenetic dataset, the recommended subset is a single patient cohort:

- `KTN1020cells*` = pre-treatment / non-resistant state
- `KTN102OPcells*` = post-chemotherapy / resistant state
- `KTN1020`, `KTN102OP`, `KTN102Blood` = bulk WXS support runs

This is intentionally narrower than the full study because mixing patients or assay types too early would confound the binary state model and produce a tree that is harder to interpret biologically.

The working first-pass selection is:

- 64 pre-treatment single-cell runs
- 64 post-treatment single-cell runs
- 3 bulk support runs

The 128-cell cap matches this workspace's `tree_width = 128`.

After QC, you can replace the first-pass cell selection with a higher-quality subset and retrain with a larger `tree_width` if you need a bigger empirical tree.
