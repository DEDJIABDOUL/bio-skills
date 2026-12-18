# Genomic Traps

Each of these yields plausible output with no error message.

## Coordinates

| Format | Base | Interval |
|---|---|---|
| BED, bedGraph, BAM (binary) | 0 | half-open |
| SAM, VCF, GFF/GTF | 1 | closed |

`BED start = GTF start - 1`; `BED end = GTF end`. Test any conversion on a one-base feature.

## Builds and contigs

- `chr1` and `1` naming: intersections come back empty or partial. An empty result is a suspect, not a finding.
- The original UCSC hg19 `chrM` is a different sequence from the GRCh37 `MT` (rCRS). Renaming it does not convert it.
- GRCh38 with ALT contigs and an aligner that is not ALT-aware gives MAPQ 0 in regions such as HLA.
- Liftover drops and reorders records, and can swap REF/ALT. Report the count lost, then re-check REF against the target FASTA.

## Variants

- One indel has many representations. Left-align and normalise against the same FASTA, and split multiallelics, before any comparison or annotation join.
- A missing genotype (`./.`) is not homozygous reference (`0/0`).

## Counts and identifiers

- Strandedness for dUTP libraries: featureCounts `-s 2`, htseq `reverse`, Salmon `ISR` (paired-end), STAR `ReadsPerGene` column 4. The wrong setting loses most counts quietly.
- DESeq2 and edgeR model raw counts (or tximport-style estimates with offsets), not TPM, FPKM or log values.
- Spreadsheets turn gene symbols into dates (`SEPT2`, `MARCH1`). Join on stable IDs, and decide explicitly what happens to version suffixes (`ENSG... .12`) and to PAR duplicates.
- Symbol joins are many-to-many. Count rows before and after every join.

## Alignment

- STAR's MAPQ 255 means uniquely mapped; the SAM specification reads 255 as unavailable.
- Sort order depends on locale. Use `LC_ALL=C` for `sort`, `join` and `comm`.
