---
name: ask-bio
description: Ask which bio-skills skill or flow fits your situation.
disable-model-invocation: true
---

# Ask Bio

Find where the user stands, name the one skill to run next, and say why in a sentence. Read that skill's `SKILL.md` before describing it in detail.

New or vague idea? Always start with `/bio-skills:anamnesis`, which questions the user and writes `PROJECT_BRIEF.md`.

## Flow A: question to result

1. `/bio-skills:study-design`: biological question to `ANALYSIS_PLAN.md`.
2. `/bio-skills:data-contract`: prove the inputs are what the plan says they are.
3. `/bio-skills:omics-analysis`: read the specialist guide, then choose pipeline and parameters.
4. `/bio-skills:workflow-setup`: get the pipeline running, from tiny test to full dataset.
5. `/bio-skills:pipeline-monitoring`: follow the run, then account for every sample. Then return to `omics-analysis` for QC gates, statistics and interpretation.
6. `/bio-skills:refute`: attack the main results before believing them.
7. `/bio-skills:analysis-review`: validity, reproducibility, plan compliance.
8. `/bio-skills:repro-release`: freeze it so that someone else gets the same numbers.

If no maintained pipeline fits, insert flow B before step 4.

## Flow B: idea to tool or pipeline

1. `/bio-skills:bio-issues`: cut the brief into small, checkable issues.
2. `/bio-skills:bio-env`: install the tools in a declared environment.
3. `/bio-skills:workflow-design` for a pipeline, `/bio-skills:tool-dev` for a tool.
4. `/bio-skills:pipeline-tdd`: build one slice at a time against a known answer.
5. `/bio-skills:bio-commit`: commit without leaking data.
6. `/bio-skills:bio-ci`: test every push, then automate releases.

## At any time

- Crash, or a result that looks wrong: `/bio-skills:diagnosing-pipelines`.
- After an incident or a finished project: `/bio-skills:retro`.
- Pipeline figure or schematic: `/bio-skills:bio-diagrams`.
- Data already in hand, no plan: flow A, step 1. The design may be fixed, but the claims it supports are not.
- Inherited analysis, or a paper to reproduce: `/bio-skills:analysis-review`, then `/bio-skills:repro-release`.
