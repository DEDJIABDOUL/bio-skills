---
name: workflow-design
description: Design the steps, boundaries and engine of a bioinformatics workflow. Use when structuring or refactoring a Nextflow, Snakemake, WDL or script-based pipeline, choosing between an existing pipeline and a custom one, or when a workflow is slow, costly or hard to test.
---

# Workflow Design

## 1. Buy before build

Look for a maintained community pipeline first. Build custom only after naming the requirement it fails to meet. Often the custom part is a small step **after** the standard pipeline.

For custom work, match the engine to the case: a script for a one-off linear analysis; Snakemake for file-centred work on a workstation or cluster; Nextflow for many samples across cluster and cloud. An engine the team already runs wins ties.

## 2. Draw the graph

Produce a table, one row per step: `step | input | output | scatter unit (sample, chromosome, cohort) | gather key | tool`.

Place **seams** (step boundaries) where at least one holds:

- the intermediate is a standard format that another tool could consume;
- it is expensive to recompute and useful to cache;
- resource needs change sharply (CPU, memory, GPU);
- the scatter unit changes.

Otherwise keep commands together: streaming `align | sort` in one step avoids writing a huge intermediate.

## 3. Rules for every step

- **Keyed**: data travels with its sample metadata, and gathers join on a key. Arrival order is nondeterministic, so joining by position swaps samples silently.
- **Pure**: declared inputs, parameters and container in; declared outputs out. No network, no hidden paths, no in-place edits of inputs, which also break caching.
- **Loud**: a failure inside a pipe fails the step. Nextflow's default shell lacks `pipefail`, so set `process.shell = ['/bin/bash', '-euo', 'pipefail']`. Assert outputs are non-empty and plausible, beyond merely existing.
- **Pinned**: one container or lockfile per step, fixed version.
- **Seeded**: random steps expose the seed as a parameter.

## 4. Separate what changes

Keep workflow logic, parameters (science), and the execution profile (infrastructure) in separate files. Moving from laptop to cluster changes only the profile.

## 5. Size it

Run one typical sample and the largest sample, and record time, peak memory and disk from the engine's trace. Extrapolate total cost and tell the user **before** the full run. Retry with more memory only on out-of-memory exits (137 and the scheduler's equivalent); other errors should fail at once. Snakemake cannot filter retries by exit code, so enable them only on the memory-hungry rules.

Done when the table is complete, every gather has a key, and the user has approved the graph.
