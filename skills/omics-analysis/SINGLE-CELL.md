# Single-cell, Single-nucleus and Spatial

If the skills "bio-research:single-cell-rna-qc" or "bio-research:scvi-tools" are available, use them for the hands-on QC and modelling steps.

## Design traps

- The **donor or animal is the unit**, not the cell. Ten thousand cells from one donor is `n = 1`.
- One condition per capture run confounds them. Spread conditions across runs, or multiplex with hashing or genotype.
- Dissociation loses fragile cell types and induces stress genes. Nuclei and whole cells are not interchangeable.

## Pipeline

1. Count with Cell Ranger, STARsolo or alevin-fry. Include intronic reads for nuclei.
2. **Per capture, before merging**: call cells, estimate ambient RNA (SoupX, CellBender), detect doublets (scDblFinder, Scrublet).
3. Filter on counts, genes and mitochondrial fraction **jointly**, with per-sample adaptive limits (MAD). A fixed 5% mitochondrial cutoff removes real cells in heart, kidney or liver.
4. Normalise, select variable genes, reduce, then integrate only if batches separate the same cell types.
5. Cluster at several resolutions and keep conclusions that hold across them. Annotate with several markers per type plus a reference.
6. **Between conditions: pseudobulk** per donor and cell type, then a bulk model. Keep raw counts in the object for this.
7. Cell proportions need a compositional method (scCODA, propeller) with donors as replicates.

## QC gates

- The barcode rank plot has a clear knee.
- Haemoglobin or other dominant transcripts in every cell type indicate ambient RNA.
- A cluster expressing two lineages' markers may be doublets; one from a single donor may be a batch.
- After integration, known distinct types remain separate. Mixing that is too perfect signals over-correction.

## Interpretation limits

- UMAP distances, sizes and densities are not quantitative.
- Marker p-values between clusters are inflated, since the same data defined the clusters. Use them to rank.
- Integrated or imputed values are for embedding and clustering, not for differential tests.
- Trajectories impose an order, even when none exists. Ligand-receptor scores are hypotheses.

## Spatial

Spots may hold several cells: deconvolve before naming a type. In imaging assays, segmentation errors leak transcripts between neighbours. Neighbouring spots are correlated, so the tissue section or donor remains the unit.
