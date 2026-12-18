---
name: omics-analysis
description: Specialist guidance for analysing omics data end to end. Use for bulk RNA-seq, single-cell or spatial RNA-seq, germline or somatic variant calling, ATAC-seq, ChIP-seq, CUT&RUN, DNA methylation, 16S or shotgun metagenomics, proteomics, or combining several omics.
---

# Omics Analysis

## 1. Load the specialist guide

Read the guide for the assay **before** choosing tools or parameters:

| Assay | Guide |
|---|---|
| Bulk RNA-seq, 3' tag counting | [BULK-RNASEQ.md](BULK-RNASEQ.md) |
| Single-cell, single-nucleus, spatial | [SINGLE-CELL.md](SINGLE-CELL.md) |
| WGS, exome, panels: germline or somatic | [VARIANTS.md](VARIANTS.md) |
| ATAC, ChIP, CUT&RUN, methylation | [EPIGENOME.md](EPIGENOME.md) |
| 16S, ITS, shotgun metagenomics | [METAGENOMICS.md](METAGENOMICS.md) |
| Mass-spectrometry proteomics | [PROTEOMICS.md](PROTEOMICS.md) |

No guide fits? Say so, and build the same four parts (design traps, pipeline, QC gates, interpretation limits) from the assay's current best-practice papers.

Numbers in the guides are **orientation**, not laws: they vary with tissue, kit and depth. Compare samples with each other and with a published dataset of the same kind. Check current tool versions and documentation before running.

## 2. Preconditions

- `ANALYSIS_PLAN.md` exists; otherwise call the Skill tool with "bio-skills:study-design".
- Inputs are verified in `DATA.md`; otherwise call it with "bio-skills:data-contract".

## 3. Run through gates

1. **One sample** from start to end, then look at the raw signal in a genome browser or equivalent.
2. **All samples**, then the **QC gate**: a table of samples by metrics, with a verdict for each. Exclusions follow the plan's rules and are decided before looking at the outcome.
3. **Structure**: PCA or similar, coloured by every known variable, technical ones included. Explain the main axes before testing anything.
4. **Positive control**: something that must be true (a knocked-out gene goes down, sex genes separate the sexes, a known marker is in its cell type). If it fails, stop and call the Skill tool with "bio-skills:diagnosing-pipelines".
5. **Planned tests**, with the model in the plan.
6. **Robustness**: does the main result survive a permuted-label control, dropping any one sample, and a reasonable alternative method?

## 4. Interpret

For each main result, give effect size, uncertainty, number of independent units, and the **strongest alternative explanation**. Separate what was measured, what was inferred, and what is speculation. Enrichment and network results are hypotheses to test.

## Combining omics

Confirm first that the layers come from the same samples, and check identity by genotype where possible. Analyse each layer alone, then integrate. Match the method to the question: shared axes of variation (MOFA-type factor models), prediction (nested cross-validation), or mechanism (a priori links such as peak to gene). Agreement between layers sharing a batch can be the batch.

Done when every gate has a recorded verdict and each planned contrast has a result, including the negative ones.
