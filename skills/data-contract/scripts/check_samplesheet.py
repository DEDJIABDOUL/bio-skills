#!/usr/bin/env python3
"""Check an omics samplesheet. Exit 0: no errors. 1: errors found. 2: unusable input."""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

MISSING = {"", "na", "n/a", "nan", "null", "none", "unknown"}


def components(pairs):
    """Group conditions that are linked, directly or not, by shared batches.

    In an additive condition + batch model, a contrast between two conditions
    is estimable exactly when both fall in the same group.
    """
    groups = []  # list of (conditions, batches)
    for cond, batch in pairs:
        conds, batches, rest = {cond}, {batch}, []
        for c, b in groups:
            if c & conds or b & batches:
                conds |= c
                batches |= b
            else:
                rest.append((c, b))
        groups = rest + [(conds, batches)]
    return sorted(sorted(c) for c, _ in groups)


def read_sheet(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        text = handle.read()
    header = text.split("\n", 1)[0]
    delimiter = max(",\t;", key=header.count)
    reader = csv.DictReader(text.splitlines(), delimiter=delimiter)
    return delimiter, reader.fieldnames or [], list(reader)


def check(fields, rows, args):
    errors, warnings = [], []
    required = [args.sample, args.condition, args.unit, *args.batch]

    for number, row in enumerate(rows, 1):
        if None in row or None in row.values():
            errors.append(f"row {number}: wrong number of columns")
        for col in fields:
            value = row.get(col) or ""
            if value != value.strip():
                errors.append(f"row {number}: stray whitespace in '{col}': {value!r}")
            row[col] = value.strip()
        for col in dict.fromkeys(required):
            if row[col].lower() in MISSING:
                errors.append(f"row {number}: missing value in '{col}'")
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", row[args.sample]):
            warnings.append(f"row {number}: unsafe characters in sample name {row[args.sample]!r}")

    for col in dict.fromkeys(required):
        spellings = defaultdict(set)
        for row in rows:
            spellings[row[col].lower()].add(row[col])
        for variants in spellings.values():
            if len(variants) > 1:
                errors.append(f"'{col}' values differ only by case: {sorted(variants)}")

    by_sample = defaultdict(list)
    for row in rows:
        by_sample[row[args.sample]].append(row)
    for sample, group in by_sample.items():
        for col in dict.fromkeys([args.condition, args.unit]):
            values = sorted({r[col] for r in group})
            if len(values) > 1:
                errors.append(f"sample '{sample}' has conflicting '{col}': {values}")
        if len(group) > 1:
            warnings.append(f"sample '{sample}' is on {len(group)} rows: confirm these are lanes or runs to merge")

    files = Counter()
    for row in rows:
        for col in args.files:
            if row[col]:
                files[row[col]] += 1
    for name, count in files.items():
        if count > 1:
            errors.append(f"file listed {count} times: {name}")
        if "://" not in name:
            path = Path(args.base) / name
            if not path.is_file():
                errors.append(f"file not found: {name}")
            elif path.stat().st_size == 0:
                errors.append(f"file is empty: {name}")

    units = defaultdict(set)
    for row in rows:
        units[row[args.condition]].add(row[args.unit])
    if len(units) < 2:
        warnings.append(f"only one level in '{args.condition}': nothing to compare")
    for cond, members in sorted(units.items()):
        if len(members) < 2:
            errors.append(f"condition '{cond}' has {len(members)} unit: no inference possible")
        elif len(members) < 3:
            warnings.append(f"condition '{cond}' has only {len(members)} units")

    for col in args.batch:
        groups = components({(r[args.condition], r[col]) for r in rows})
        if len(groups) > 1:
            errors.append(f"'{args.condition}' is confounded with '{col}': no shared batch links {groups}")
    return errors, warnings, units


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheet")
    parser.add_argument("--sample", default="sample")
    parser.add_argument("--condition", default="condition")
    parser.add_argument("--unit", help="independent experimental unit (default: the sample column)")
    parser.add_argument("--batch", action="append", default=[], help="repeatable")
    parser.add_argument("--files", action="append", default=[], help="column of file paths, repeatable")
    parser.add_argument("--base", default=".", help="folder that relative file paths start from")
    args = parser.parse_args(argv)
    unit_given = args.unit is not None
    args.unit = args.unit or args.sample

    try:
        delimiter, fields, rows = read_sheet(args.sheet)
    except (OSError, UnicodeDecodeError, csv.Error) as exc:
        print(f"ERROR cannot read sheet: {exc}")
        return 2
    absent = [c for c in [args.sample, args.condition, args.unit, *args.batch, *args.files] if c not in fields]
    if absent or not rows:
        print(f"ERROR missing columns {absent}; found {fields}" if absent else "ERROR no data rows")
        return 2

    errors, warnings, units = check(fields, rows, args)
    if delimiter == ";":
        warnings.append("semicolon-delimited: most pipelines expect commas")
    if not unit_given:
        warnings.append("no --unit given: each sample was counted as an independent unit")
    for message in errors:
        print(f"ERROR {message}")
    for message in warnings:
        print(f"WARN  {message}")
    print("units per condition: " + ", ".join(f"{c}={len(u)}" for c, u in sorted(units.items())))
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
