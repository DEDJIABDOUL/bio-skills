---
name: study-design
description: Interview that turns a biological question into a written analysis plan. Use when planning an omics experiment or analysis, choosing replicates, sequencing depth, contrasts or a statistical model, or before analysing a dataset that has no plan.
---

# Study Design

Interview the user until the analysis is decided **before** the results are seen. The output is `ANALYSIS_PLAN.md`.

If `PROJECT_BRIEF.md` exists, read it and ask only what it leaves open. If the project itself is still vague, call the Skill tool with "bio-skills:anamnesis" first.

Work in rounds. Each round asks every question whose prerequisites are settled, numbered, each with your recommended answer, then waits. Look up facts yourself (metadata files, GEO/SRA records, tool docs); decisions belong to the user.

## The decision tree

Ask in this order, since each level constrains the next:

1. **Claim.** What sentence would the paper contain if this worked? What result would refute it? Is it exploratory or confirmatory?
2. **Experimental unit.** What was independently assigned or sampled: patient, mouse, culture, plant? Cells, lanes, technical repeats and reads are not units. `n` counts units only.
3. **Contrasts.** Which comparisons exactly, written as `A vs B, within C, adjusting for D`?
4. **Nuisance structure.** Batch, sex, donor, extraction date, sequencing run, centre. Which are crossed with the condition, and which are **confounded** with it?
5. **Assay fit.** Can this assay observe the claim? (Expression is not activity; bulk is not cell-type specific; short reads miss many structural variants.)
6. **Replication and depth.** Base it on a power calculation with a stated effect size and dispersion source. If neither is known, say so and propose a pilot. For most differential designs, units buy more power than depth.
7. **Model and error control.** Model formula, test, multiple-testing procedure, threshold, effect-size cutoff.
8. **Exclusion rules.** QC thresholds for dropping a sample, fixed now.
9. **Validation.** Orthogonal assay, independent cohort or held-out data.
10. **Constraints.** Consent, controlled access, where data may be processed, compute and budget.

## Stop signs

Raise these immediately, outside the round order:

- Condition fully confounded with a batch: no model can rescue that contrast. Redesign, or downgrade the claim.
- One unit per group: no inference to the population. Descriptive only.
- Human genetic data heading to a service that the consent or access agreement does not cover.

## ANALYSIS_PLAN.md

One heading per level above, holding the decision and its reason. Finish with:

- **Deviations**: empty table (date, change, reason, results already seen: yes/no). Later changes go here, and the sections above stay as written.
- **Claims this design cannot support**: at least one.

## CLAIMS.md

Open the claims register with one row per planned claim, status `planned`. Later skills fill in the rest:

| ID | Claim | Evidence (file, commit) | Attacks | Status |
|---|---|---|---|---|

Done when every level has a decision or an explicit "unknown, resolved by X", every planned claim has a row, and the user has confirmed the plan.
