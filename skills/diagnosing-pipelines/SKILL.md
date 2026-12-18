---
name: diagnosing-pipelines
description: Diagnosis loop for bioinformatics pipelines that crash or yield suspicious results. Use when a Nextflow, Snakemake, SLURM or tool run fails, or when results look wrong, such as low mapping rate, zero or too many DE genes, odd PCA clusters, missing variants or irreproducible numbers.
---

# Diagnosing Pipelines

No theory before a **tight loop**: one command, already run, that goes red on this exact symptom in seconds or minutes.

Redact secrets and patient identifiers from anything you show.

## 1. Classify

- **Loud**: non-zero exit, crash, missing file. Go to 2A.
- **Silent**: completed, but the result is implausible. Go to 2B.

## 2A. Loud: reach the real error

The engine's message is rarely the cause. Open the failing task's own directory and read its command, stderr and exit code (Nextflow: `.command.sh`, `.command.err`, `.exitcode`; Snakemake: the rule's log). Re-run that one command there, in the same container.

- 137: killed, usually out of memory. Confirm in the scheduler accounting.
- 141: SIGPIPE, often `head` closing a pipe under `pipefail`.
- 127: command not found, so the wrong container or environment.
- Failure in step N with a tiny or truncated input: suspect step N-1.

## 2B. Silent: find the first wrong number

State what was expected, what was seen, and where the expectation comes from. Then build a **read ledger** for one good and one bad sample: counts at every boundary (raw, trimmed, aligned, unique, deduplicated, assigned, tested). The first step where the two diverge, or where the loss is unexplained, is the place to look.

Open the raw evidence too. Look at a few loci in IGV or with `samtools view`: a known housekeeping gene, a known variant, a knocked-out gene.

| Symptom | Check first |
|---|---|
| Low mapping rate | species, contamination, adapters, R1/R2 mismatch, wrong index |
| High mapping, low gene assignment | strandedness, annotation build, contig names, rRNA or intronic reads |
| Empty or tiny intersection | `chr` prefix, build, 0/1-based coordinates, sort order |
| Zero DE genes | swapped labels, low power, missing covariate |
| Thousands of DE genes | batch confounding, pseudoreplication, normalised values used as counts |
| PCA groups by something else | batch, sex, sample swap |
| p-value histogram not flat on the right | wrong model, hidden structure |
| Known variant missing | coverage there, filters, MAPQ 0, representation |
| Different numbers on each run | seed, threads, unpinned version, join by arrival order, stale cache |

## 3. Minimise

Shrink to one sample, one region and one step while it stays red. Subsample reads by name so that pairs survive. Symptoms that only exist across samples (DE, PCA) keep their samples: shrink the genes instead.

## 4. Hypothesise and test

Write 3 to 5 ranked hypotheses, each with a prediction: "if the strand flag is wrong, switching it raises assignment from 8% to about 70%". Show them to the user, then change **one variable at a time**. A known-good public dataset through the same pipeline separates "bad data" from "bad code".

**The result may be real.** Keep "this is biology" in the list, with its own prediction.

## 5. Fix and lock

1. Turn the minimised case into a failing test, then fix.
2. Add a runtime assertion where the silent error would have been caught.
3. Invalidate stale caches and list **every earlier result the bug touched**, figures and tables included. Tell the user.
4. If the change was made after seeing results, record it under Deviations in `ANALYSIS_PLAN.md`.

Done when the loop is green, the original full case is confirmed, and the affected results are listed. "It now gives the expected answer" is not proof: the cause must be explained.
