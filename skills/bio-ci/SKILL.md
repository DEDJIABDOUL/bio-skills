---
name: bio-ci
description: Set up continuous integration and delivery for a bioinformatics tool or pipeline. Use when creating or fixing GitHub Actions, running pytest, nf-test or Snakemake tests automatically, caching conda environments, or automating releases and containers.
---

# Bio CI/CD

CI answers one question on every push: **does a clean machine still get the right answer on the tiny dataset?**

## 1. Local first

The test command must pass locally, in the declared environment, before it goes into CI. If there are no tests with a known answer, call the Skill tool with "bio-skills:pipeline-tdd" first: a pipeline that merely runs proves little.

## 2. Continuous integration

Start from [ci.yml](ci.yml), placed at `.github/workflows/ci.yml`. It builds the project's own `environment.yml`, so CI and laptops share one source of truth. Adapt the final commands:

- Python tool: `pytest`
- R package: `R CMD build .`, then `R CMD check` on the tarball
- Nextflow: `nf-test test`
- Snakemake: `snakemake --lint`, then a run on the test data

Constraints:

- **Small**: synthetic or tiny open data, under 10 minutes. Standard runners have little memory and disk, so a human genome index does not fit.
- **Offline data**: fixtures live in the repo. A test that downloads from SRA fails for reasons unrelated to the code.
- **Least privilege**: `permissions: contents: read`, widened per job only when needed. No patient data, ever.
- **Current actions**: look up each action's latest major version before writing it. Pin third-party actions to a commit SHA when the workflow holds secrets.

Put full-size runs on a schedule or a manual trigger, on suitable hardware.

## 3. Delivery

Add only what the project needs, triggered by a version tag and dependent on green tests:

- GitHub release with the changelog entry;
- container pushed to GHCR, its digest recorded in the release;
- PyPI through trusted publishing, which avoids a stored token;
- Bioconda through a recipe pull request, then automated version bumps.

Registry accounts, secrets and branch protection are the user's to set up: give exact steps. Confirm before the first real publication, since versions on registries cannot be reused.

## 4. Prove it

Push to a branch, then follow the run with `gh run watch` and read failures with `gh run view --log-failed`. Then **break a test on purpose** on a scratch branch and confirm that CI goes red.

A failure that occurs only in CI usually comes from an undeclared dependency, locale, thread count, or file-name case.

Done when one green run and one deliberate red run have both been seen.
