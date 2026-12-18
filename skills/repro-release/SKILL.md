---
name: repro-release
description: Freeze a bioinformatics analysis so others get the same numbers. Use when preparing a paper's code and data, a pipeline version, a Zenodo/GEO/SRA/ENA deposit, a methods section, or a handover.
---

# Reproducible Release

The test is a **clean-room run**: a fresh clone, on another machine or an empty container, reproduces the key results using only the README.

## 1. Define the target

List the figures, tables and numbers that must come back, each with a tolerance (exact, or within X). Map each to the command and code that produce it.

Read `CLAIMS.md` if present. Every claim made in the release needs evidence and a tested status; show the user any that is still `planned`, weakened or refuted, so that the text can be changed to match.

## 2. Freeze

- Code: a tagged commit, clean tree.
- Environment: containers by digest (a tag can move), or a lockfile with exact versions.
- Reference bundle: URLs, releases, checksums.
- Data: accessions and checksums. Parameters: the actual file used, seeds included.

## 3. Screen for what must stay private

Before anything leaves the machine, search files **and git history** for credentials, patient identifiers, dates of birth, internal paths and sample-to-person keys. Individual-level human genotypes and reads normally belong in controlled access (EGA, dbGaP), as the consent dictates. Check licences for redistributed databases.

Show the list of files to be released and get the user's approval. Deposits and DOIs are effectively permanent, so publishing is the user's call.

## 4. Clean-room run

Clone into an empty directory, follow the README literally, and compare with step 1. Fix the README or code at each obstacle and start again from empty. If full data is too heavy, run the test dataset and state which results remain unverified.

## 5. Write it down

- **README**: what it does, requirements, one command for the test data, one for the full run, expected time and resources.
- **Methods**: generated from the frozen configuration, not from memory: tool, version, non-default parameters, reference releases, model formula, thresholds, exclusions, deviations from the plan.
- **LICENSE** and **CITATION.cff**, crediting the tools used.

Done when the clean-room run matches every target within tolerance, or each gap is written in the README.
