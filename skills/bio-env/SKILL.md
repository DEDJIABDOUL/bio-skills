---
name: bio-env
description: Install bioinformatics tools and manage conda, mamba, micromamba or container environments. Use when installing samtools, STAR, Nextflow, R/Bioconductor or similar tools, writing or fixing an environment.yml, solving dependency conflicts, or setting up bioinformatics on Windows with WSL.
---

# Bio Environments

Every tool lives in a **declared** environment: a file in the repo is the source of truth, and the installed environment can be deleted and rebuilt from it.

## 1. Look before installing

Report what exists: OS and architecture, `conda`/`mamba`/`micromamba`/`docker`/`apptainer`, existing environments, and free disk space.

**Windows**: Bioconda has no native Windows packages. Work in WSL2, and keep projects and data inside the Linux filesystem (`~/`), since `/mnt/c` is much slower. Run commands from Windows with `wsl -- bash -lc '...'`.

**Apple Silicon**: check that the package exists for `osx-arm64`; otherwise use an `osx-64` environment or a container.

If no manager exists, propose **Miniforge**: it provides both `conda` and `mamba`, and the conda modes of Nextflow and Snakemake call `conda`. Keep micromamba for CI and containers. The commands below use `micromamba`; `mamba` or `conda` accept the same ones except where noted. Installing a manager, editing shell start-up files or using `sudo` needs the user's agreement first.

## 2. Declare

Start from [environment.yml](environment.yml). Rules:

- Channel order: `conda-forge`, then `bioconda`, with strict channel priority. Leave out `defaults`.
- Pin major.minor of every tool that affects results.
- List only direct dependencies.
- **One environment per purpose.** Split when tools conflict; in a pipeline, use one per step.
- R packages come from conda (`r-*`, `bioconductor-*`). Mixing in `install.packages()` breaks rebuilds.
- pip packages go last, under `pip:`, and only when conda lacks them.

Check that a package and version exist (`micromamba search -c conda-forge -c bioconda <name>`) before pinning them.

## 3. Create and prove

Create from the file, never by a series of manual installs. Then run each tool for real: `--version`, plus one tiny command. A tool can install and still fail on a missing shared library.

Done when every declared tool has run, and the versions were shown to the user.

## 4. Lock

Commit `environment.yml` (intent) and a lockfile (exact builds): `conda-lock`, or `micromamba env export --explicit > linux-64.lock` (with conda: `conda list --explicit`). The explicit export omits pip packages. For release, build a container and refer to it by digest.

To change a tool: edit the file, rebuild, rerun the tests, commit both files together.

## When it breaks

- **Unsolvable**: read which two packages clash. Loosen the least important pin, or split the environment. Forcing the install only moves the failure to runtime.
- **Wrong tool runs**: `type -a <tool>` shows what shadows it. Also check `PYTHONPATH`, `R_LIBS_USER` and `~/.local`.
- **Library error** (`libcrypto`, `GLIBCXX`): usually mixed channels. Rebuild from the file.
- **Works in the shell, fails in a script**: the environment is not activated there. Use `micromamba run -n <env> <command>`.

Rebuild a damaged environment under a new name. Deleting an environment needs the user's agreement.
