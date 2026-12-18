---
name: data-contract
description: Verify omics inputs before any compute is spent. Use when receiving FASTQ/BAM/VCF/count data, writing a samplesheet, choosing a reference genome or annotation, or joining files that may differ in genome build, contig naming or coordinates.
---

# Data Contract

A **contract** states what each input is, and a check proves it. Filenames and emails are claims, not proof. Record the contract in `DATA.md`; keep raw data read-only.

## 1. Inventory

For every input: source (accession or provider), date, checksum, format, and who may access it. Verify against the provider's checksums when they exist; otherwise compute them now so that later changes are detectable.

Done when every file has a row in `DATA.md`.

## 2. Samplesheet

Run `scripts/check_samplesheet.py` from this skill's directory (Python standard library only):

```
python check_samplesheet.py sheet.csv --condition treatment --unit donor --batch run --batch sex --files fastq_1 --files fastq_2
```

It catches missing values, conflicting labels, reused files, too few units, and batch confounding. Batches are tested one at a time, so check the rank of the full design matrix as well when there are several.

Done when it exits 0 and each warning is fixed or explained in `DATA.md`.

## 3. Reference

Pin one **reference bundle**: genome (provider, build, patch, with or without ALT/decoy contigs), annotation (provider, release), and every index built from them, with checksums. "hg38" alone is not a pin.

Whenever two files meet, compare their contig names **and lengths** (`samtools view -H`, `.fai`, VCF header). Same names with different lengths means different builds.

Read [GENOMIC-TRAPS.md](GENOMIC-TRAPS.md) when converting formats, joining files, or lifting over.

## 4. Identity and content

Test the claims that metadata makes, using the data itself:

- Integrity: `gzip -t`, `samtools quickcheck`, equal read counts in R1 and R2.
- Species and contamination: screen a read subset against several genomes.
- Sex: XIST and chrY signal against recorded sex.
- Relatedness: genotype concordance between samples from the same donor, and between tumour and normal.
- Strandedness: infer it from aligned reads, whatever the kit sheet says.

Done when each applicable claim is marked confirmed, contradicted or untestable in `DATA.md`. **A contradiction stops the analysis**: take it to the user, since a swapped label corrupts everything downstream.
