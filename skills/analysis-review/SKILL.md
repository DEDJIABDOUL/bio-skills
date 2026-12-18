---
name: analysis-review
description: Review a bioinformatics analysis or pipeline on three separate axes - validity, reproducibility, and compliance with its plan. Use before sharing or publishing results, when auditing a notebook, pipeline, figure or manuscript's methods, or when reviewing someone else's omics analysis.
---

# Analysis Review

Review three axes **separately** and report them separately: an analysis can be perfectly reproducible and wrong. If the user agrees to subagents, give each axis to its own; otherwise make three distinct passes.

First pin what is under review: commit, results folder, and the claims made. Read `ANALYSIS_PLAN.md`, `DATA.md` and `CLAIMS.md` if present.

## Axis 1: Validity

- **Pseudoreplication**: is `n` the number of independent units? Cells tested as replicates across donors is the classic case; aggregate per donor (pseudobulk) or model the donor.
- **Confounding**: can the contrast be separated from batch? "Batch-corrected" does not settle it.
- **Corrected data in tests**: batch goes in the model; corrected matrices are for visualisation.
- **Double dipping**: clusters defined and then tested on the same genes; features selected before cross-validation.
- **Leakage**: the same patient, family or homologous sequence on both sides of a split; normalisation fitted on all the data.
- **Multiple testing**: corrected over every test performed, including abandoned ones.
- **Background**: enrichment uses the genes that could have been detected, not the whole genome.
- **Difference of significance**: "significant in A, not in B" is not a test of A against B. Look for the interaction.
- **Effect size**: reported with uncertainty, beside the p-value.
- **Overclaiming**: causal words on associations; UMAP distances read as biology; predicted function stated as fact.

## Axis 2: Reproducibility

- Can a stranger get from raw data to each figure with documented commands? Try it, at least on the test dataset.
- Versions, containers, reference bundle and seeds pinned?
- Any manual step, absolute path, or notebook run out of order?
- Every number in the text traceable to a file and to the code that wrote it?

## Axis 3: Plan

- Planned contrasts that are missing, and unplanned ones that are presented as planned.
- Exclusions and thresholds that differ from the plan.
- No plan? Say so, and treat every finding as exploratory.

## Report

One section per axis. For each finding: location, evidence, the claim it affects, and the cheapest check or fix. Grade it **blocks the claim**, **weakens the claim** or **polish**. Say what you could not check.

End with each main claim marked supported, weakened or unsupported, and carry that status into `CLAIMS.md`.

Done when every checklist line is answered, even by "not applicable", and every main claim has a status.
