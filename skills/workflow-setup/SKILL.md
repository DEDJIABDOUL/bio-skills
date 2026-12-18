---
name: workflow-setup
description: Put a bioinformatics workflow in place and get it running. Use when launching an nf-core pipeline, scaffolding a new Nextflow or Snakemake project, configuring it for a laptop, WSL, SLURM cluster or cloud, or moving from a test run to the full dataset.
---

# Workflow Setup

Climb a **ladder** of runs, each larger than the last. A rung must pass before the next one, so errors cost minutes instead of days.

Two choices come first. For omics data, the pipeline and parameters come from the assay's guide: if it has not been read, call the Skill tool with "bio-skills:omics-analysis". For custom pipelines, the steps must be agreed: if not, call it with "bio-skills:workflow-design".

## 1. Ground

Establish where it will run: cores, memory, free disk, scheduler, container runtime, internet access on compute nodes. Plan for working files several times larger than the raw data. If tools are missing, call the Skill tool with "bio-skills:bio-env".

## 2. Scaffold

**Existing pipeline**: pin the release (`-r <version>`), keep parameters in a `params.yaml` and site settings in a separate config. Customise through config, leaving the pipeline's code untouched.

**Custom pipeline**:

```
project/
├── main.nf or workflow/Snakefile
├── modules/ or workflow/rules/    one file per step
├── conf/ or profiles/             one file per machine
├── assets/samplesheet.csv
├── envs/                          pinned environments
├── tests/                         tiny data and expected results
├── ANALYSIS_PLAN.md, DATA.md, RUNS.md
└── results/, work/                ignored by git
```

Start from [nextflow.config](nextflow.config) or, for Snakemake 8 and later, [snakemake-profile.yaml](snakemake-profile.yaml) saved as `profiles/default/config.yaml`.

Clusters: submit through the engine's executor and run the engine itself as a job or in `tmux`, not on a bare login shell. Put working files on scratch, and read the site's documentation for account, partition and limits. Pre-download containers and references if compute nodes are offline.

## 3. The ladder

1. **Dry run**: graph and samplesheet only (`-preview` or `-stub-run`; `snakemake -n`).
2. **Test profile**: the pipeline's own tiny dataset, on this machine. It separates setup problems from data problems.
3. **One real sample**, subsampled, then complete. Check the outputs by eye.
4. **Largest or worst sample**: sets time, memory and disk. Extrapolate the total and give it to the user.
5. **Full run**, after the user agrees to the cost. Call the Skill tool with "bio-skills:pipeline-monitoring" before launching.

## 4. Record

Add each rung 3 to 5 run to `RUNS.md`: date, command, pipeline version, parameter file, data, machine, outcome, location of results.

Relaunch with `-resume` (Snakemake resumes by itself). Keep the working directory until the results have been reviewed; deleting it loses the cache and needs the user's agreement.

Done when the full run has finished, `RUNS.md` is complete, and another person could relaunch it from the repo.
