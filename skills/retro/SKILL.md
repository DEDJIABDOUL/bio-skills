---
name: retro
description: Look back over a session, run or incident and turn its mistakes into lasting checks.
disable-model-invocation: true
---

# Retro

Improve the **environment**, so that the same mistake cannot return unnoticed. The code itself is out of scope here.

## 1. Collect

Use the current session unless the user names another source. Read the primary material: conversation, `RUNS.md`, logs, commits, the Deviations table in `ANALYSIS_PLAN.md`. List each event that cost time or endangered a result:

- a wrong assumption (build, strand, units, sample identity);
- a failure found late, and how long it stayed hidden;
- a question that should have been asked at the start;
- compute wasted;
- something the user had to correct or repeat.

## 2. Find the earliest catch

For each event, ask: **what is the earliest point at which this could have been seen, and by what?** Choose the strongest remedy that fits:

1. **Impossible by construction**: pinned reference, keyed joins, read-only raw data.
2. **Automatic check**: samplesheet rule, runtime assertion, test with a known answer, CI job.
3. **QC threshold or drift alert** in monitoring.
4. **Question** added to the project's brief or plan template.
5. **Written note**: a line in `DATA.md` or `CLAUDE.md`. The weakest option, since it relies on someone reading it.

First check whether a suitable guard already existed but was not wired in or was ignored. In that case the remedy is to connect it.

## 3. Propose

Show a table ordered by damage: `event | cost | earliest catch | remedy | effort`. Keep to the five most useful. Include one thing that went well and should be kept.

Apply the remedies the user approves, and **prove each automatic one**: replay the original mistake and watch the check go red.

If the lesson concerns a bio-skills skill rather than this project, draft an issue for the bio-skills repository, free of project data, and let the user decide whether to post it.

Done when every approved remedy is in place and proven, and the others are recorded or dropped by the user.
