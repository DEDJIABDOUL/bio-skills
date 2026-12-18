---
name: tool-dev
description: Develop a bioinformatics command-line tool or package in Python, R or another language. Use when starting a new tool, turning a script or notebook into one, adding a command or feature to it, or preparing it for PyPI, Bioconda or Bioconductor.
---

# Tool Development

## 1. Justify it

Search Bioconda, Bioconductor, nf-core modules and GitHub for an existing tool. Report the closest ones and what each lacks. Continue once the user confirms the gap; a wrapper or an upstream contribution may be enough.

## 2. Fix the interface first

Write the `--help` text and one worked example (input lines, command, output lines) **before** the code, and get the user's agreement. The example becomes the first test.

Conventions pipelines rely on:

- Standard formats in and out; say which coordinate system each one uses.
- Results on stdout or `--output`, messages on stderr, non-zero exit on any failure.
- Streams through `-`, and gzip or bgzip input, where the format allows it.
- `--version`, `--threads` if parallel, and `--seed` if anything is random.
- Errors name the file, the line and the offending value.

## 3. Structure

Three layers: **parsing** (files to records), **core** (pure functions on records, where the science lives), **CLI** (arguments and wiring). Tests hit the core directly and the CLI end to end.

Use established parsers (pysam, cyvcf2, Biopython, rtracklayer) instead of splitting VCF, SAM or GFF by hand. In Python: `pyproject.toml`, `src/` layout, a console entry point. In R: a standard package checked with `R CMD check`.

## 4. Build

Call the Skill tool with "bio-skills:bio-env" if no pinned environment exists. Then call it with "bio-skills:pipeline-tdd" and work one slice at a time, starting with the worked example.

Stream records instead of loading whole files. Profile on realistic data before optimising, then vectorise or move the hot loop to a compiled library.

## 5. Ready to share

- The worked example runs as written from a fresh install.
- Tested on real public data, not only fixtures, and compared with the closest existing tool.
- README: purpose, install, example, formats and coordinates, limits, citation.
- Licence compatible with its dependencies.

Done when a fresh environment can install the tool, run the example and pass the tests. Publishing to a registry is the user's decision.
