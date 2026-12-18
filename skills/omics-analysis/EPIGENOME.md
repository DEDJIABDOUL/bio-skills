# Epigenome

## All enrichment assays (ATAC, ChIP, CUT&RUN)

Standard routes: nf-core/atacseq, nf-core/chipseq, nf-core/cutandrun.

- Remove blacklist regions and low-MAPQ reads. Use the **effective** genome size for the build and read length.
- Differential analysis: make one consensus peak set across samples, count reads in it, then use DESeq2 or edgeR. Intersecting peak lists is not a differential test, since peaks cross the calling threshold by chance.
- **Normalisation decides the result.** Library-size, reads-in-peaks and background-bin methods can disagree in direction. If a global change is plausible (inhibitor, knock-out of a writer), use spike-ins or say that it cannot be resolved.
- Motif enrichment needs background regions matched for GC and accessibility.
- The nearest gene is often not the target. Call peak-gene links candidates unless contact or perturbation data support them.

## ATAC-seq

- Remove mitochondrial reads, and report their fraction. Apply the Tn5 shift (+4/-5) for footprinting, once only: some tools already do it.
- Expect a fragment-size ladder (below 100 bp, then about 200 bp steps), a strong TSS enrichment, and a good fraction of reads in peaks. No ladder suggests over- or under-digestion.

## ChIP-seq

- Input control from the same cells, and an antibody validated for ChIP.
- Narrow peaks for transcription factors, broad for marks such as H3K27me3 and H3K36me3.
- Check strand cross-correlation and reproducibility between replicates (IDR for narrow peaks).

## CUT&RUN and CUT&Tag

- Background is very low, so ChIP defaults call noise. Use an IgG control and a suitable caller (SEACR, or MACS with adapted settings).
- Duplicates are often real at low input. Check complexity before removing them.

## DNA methylation

- Bisulfite or enzymatic: verify conversion with an unmethylated spike-in (above about 99%). Trim M-bias positions at read ends.
- Align with a converted-genome aligner (Bismark, bwa-meth). C>T SNPs imitate loss of methylation.
- Model counts with a beta-binomial method (DSS, methylKit with overdispersion) and prefer regions to single CpGs. Set a coverage minimum.
- Arrays: remove cross-reactive and SNP probes. Test on M-values, report beta-values.
- Cell composition is the main confounder in blood and tissue: estimate it and adjust.
