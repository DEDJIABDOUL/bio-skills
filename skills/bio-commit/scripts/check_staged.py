#!/usr/bin/env python3
"""Screen staged files for omics data, large files and credentials.

Run inside a git repository. Exit 0: clean. 1: errors found. 2: not usable here.
Small data files under a test folder give a warning instead of an error.
"""
import argparse
import re
import subprocess
import sys

DATA = re.compile(
    r"\.(fastq|fq|bam|cram|sam|bcf|g?vcf|bed|bim|fam|pgen|idat|cel|h5ad|h5|loom|rds|rdata|sra|fast5|pod5|mzml|raw)"
    r"(\.(gz|bgz|bz2|xz|zst))?$",
    re.IGNORECASE,
)
TEST_DIRS = {"test", "tests", "test_data", "testdata", "fixtures"}
SECRETS = {
    "private key": re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "AWS access key": re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(rb"\b(gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})"),
    "API key": re.compile(rb"\bsk-[A-Za-z0-9_-]{32,}"),
}
MB = 1024 * 1024


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


def screen(path, size, content, max_mb):
    """Return (errors, warnings) for one staged file."""
    errors, warnings = [], []
    in_tests = bool(TEST_DIRS & {part.lower() for part in path.split("/")[:-1]})
    if size > max_mb * MB:
        errors.append(f"{path}: {size / MB:.1f} MB, limit is {max_mb} MB")
    if DATA.search(path):
        if in_tests and size <= MB:
            warnings.append(f"{path}: data file in tests, confirm it is synthetic or openly licensed")
        else:
            errors.append(f"{path}: omics data file")
    for label, pattern in SECRETS.items():
        if pattern.search(content):
            errors.append(f"{path}: looks like it contains a {label}")
    return errors, warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-mb", type=float, default=5)
    args = parser.parse_args(argv)
    try:
        names = git("diff", "--cached", "--name-only", "-z", "--no-renames", "--diff-filter=ACMT", "--ignore-submodules")
        # Paths from git diff start at the repository root, and so does ":path".
        paths = [p.decode("utf-8", "surrogateescape") for p in names.split(b"\0") if p]
        errors, warnings = [], []
        for path in paths:
            size = int(git("cat-file", "-s", f":{path}"))
            content = git("cat-file", "blob", f":{path}") if size <= 20 * MB else b""
            found = screen(path, size, content, args.max_mb)
            errors += found[0]
            warnings += found[1]
    except (OSError, subprocess.CalledProcessError) as exc:
        detail = (getattr(exc, "stderr", None) or b"").decode(errors="replace").strip()
        print(f"ERROR git failed: {detail or exc}")
        return 2
    for message in errors:
        print(f"ERROR {message}")
    for message in warnings:
        print(f"WARN  {message}")
    print(f"{len(paths)} staged file(s), {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
