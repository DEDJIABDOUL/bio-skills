# Bulk RNA-seq

## Design traps

- Three biological replicates per group is a floor; it detects mainly large changes. More replicates usually beat more depth.
- About 20 to 30 million read pairs suit gene-level analysis. Isoforms, splicing and rare transcripts need more.
- Poly(A) and rRNA-depleted libraries are not comparable; neither are very different RNA integrity levels between groups.

## Pipeline

Standard route: nf-core/rnaseq (STAR plus Salmon), then DESeq2, edgeR or limma-voom.

- Import Salmon with tximport or tximeta. For 3' tag data, use counts without length correction.
- Keep duplicates unless the library has UMIs: highly expressed genes produce them naturally.
- Filter low-count genes without looking at the groups.
- Batch and pairing go in the design formula. Use a variance-stabilised matrix for PCA and heatmaps only.
- In DESeq2, name the contrast explicitly and check the reference level. Shrunken fold changes are for ranking and display.
- To require a minimum effect, test against it (`lfcThreshold`, `treat`) instead of filtering afterwards.

## QC gates

| Check | Suspicious |
|---|---|
| Unique mapping (human, mouse) | below about 70% |
| Reads assigned to genes | low, or different between groups |
| rRNA fraction | high, or uneven |
| Gene body coverage | 3' bias in some samples only |
| Strandedness | differs between samples |
| Sample correlation | one replicate closer to another group |
| p-value histogram | anything but flat with a peak near 0 |

## Interpretation limits

- Expression change may reflect a change in **cell composition**. Check marker genes or deconvolution before claiming regulation.
- Normalisation assumes most genes do not change, or that changes balance. A global shift needs spike-ins.
- Enrichment: use tested genes as background, or a ranked method on all genes.
- mRNA level is not protein level.
