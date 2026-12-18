---
name: refute
description: Try to break a biological result before believing it. Use when a finding looks exciting, surprising or too clean, before building on it or putting it in a figure, abstract or grant, or when the user asks whether a result is real or robust.
---

# Refute

Act as the result's **opponent**. A result earns trust by surviving attacks that could have killed it. `analysis-review` reads what was done; this skill **runs new tests**.

## 1. Pin the claim

Write one sentence holding the effect, its direction, its size, the population and the comparison. Find its row in `CLAIMS.md`, or add one marked `unplanned` (create the file if needed, with the columns ID, Claim, Evidence, Attacks, Status).

If the sentence cannot be made precise enough to be false, that is the finding: return it to the user.

## 2. List the rivals

Write at least three explanations that would produce the same data **without** the claim being true: batch, cell composition, sample swap, one outlying unit, annotation or mapping artefact, selection, chance. For each, state what the data would show if it were the real cause.

## 3. Choose attacks

Pick those that best separate the claim from its rivals, cheapest first. **Write the survival criterion before running each one.**

| Attack | Kills |
|---|---|
| Permute labels within batch, rerun everything from selection onwards | chance, leakage, circular analysis |
| Leave out each independent unit in turn | one unit driving the effect |
| Negative control: genes, regions or groups where no effect can exist | systematic bias |
| Positive control: a known effect of similar size | a pipeline unable to detect it (attacks a negative result) |
| Add or remove each plausible covariate | confounding |
| Second method with different assumptions | method artefact |
| Vary each arbitrary threshold over its reasonable range | threshold choice |
| Raw evidence at the locus, feature or cell | mapping or annotation artefact |
| Independent dataset, same direction and similar size | everything specific to this dataset |

With few units, permutations are limited: 3 against 3 allows only 20 arrangements, so the smallest two-sided p-value is 0.1. State such limits.

Run every chosen attack to the end and report them all. Stopping at the first one that passes, or adding attacks until one gives the hoped-for answer, defeats the purpose.

## 4. Verdict

- **Survived**: all criteria met. Say which rivals remain untested.
- **Weakened**: holds only under some conditions. Rewrite the claim to match them.
- **Refuted**: a rival explains it better. Keep the row, since a recorded dead end saves the next person.
- **Undecided**: the attacks lacked power. Name the experiment that would settle it.

"Survived" means not yet broken, rather than proven.

Done when each rival has an attack or is listed as untested, every attack's outcome is in `CLAIMS.md`, and the user has the verdict with its strongest remaining doubt.
