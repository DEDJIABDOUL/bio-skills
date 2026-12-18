#!/usr/bin/env python3
"""Summarise a Nextflow trace file, during or after a run.

The trace lists tasks that have finished, so running tasks do not appear.
Exit 0: no unresolved failure. 1: unresolved failures. 2: unusable file.
"""
import argparse
import csv
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

TIME = {"ms": 0.001, "s": 1, "m": 60, "h": 3600, "d": 86400}
SIZE = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3, "TB": 1024**4}


def seconds(text):
    """'1h 2m 3s' -> 3723.0; None when absent. Bare numbers are raw milliseconds."""
    text = (text or "").strip()
    if text.isdigit():
        return int(text) / 1000
    parts = re.findall(r"([\d.]+)\s*(ms|s|m|h|d)(?![a-z])", text)
    return sum(float(n) * TIME[u] for n, u in parts) if parts else None


def size(text):
    """'1.5 GB' -> bytes; None when absent. Bare numbers are raw bytes."""
    match = re.fullmatch(r"([\d.]+)\s*([KMGT]?B)?", (text or "").strip())
    return float(match[1]) * SIZE[match[2] or "B"] if match else None


def human(secs):
    secs = int(secs)
    return f"{secs // 3600}h{secs % 3600 // 60:02d}m{secs % 60:02d}s"


def process_of(row):
    return row.get("process") or re.sub(r" \(.*\)$", "", row["name"])


def summarise(rows):
    """Split tasks by final outcome: a failure later retried with success is resolved."""
    succeeded = {r["name"] for r in rows if r["status"] in ("COMPLETED", "CACHED")}
    failed = [r for r in rows if r["status"] == "FAILED"]
    latest = {r["name"]: r for r in failed if r["name"] not in succeeded}
    retried = Counter(process_of(r) for r in failed if r["name"] in succeeded)
    return list(latest.values()), retried


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace")
    parser.add_argument("--top", type=int, default=10, help="processes to list")
    args = parser.parse_args(argv)
    try:
        with open(args.trace, newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle, delimiter="\t")
            fields = reader.fieldnames or []
            # A run in progress may leave a half-written last line.
            rows = [r for r in reader if None not in r.values()]
        age = time.time() - Path(args.trace).stat().st_mtime
    except (OSError, UnicodeDecodeError, csv.Error) as exc:
        print(f"ERROR cannot read trace: {exc}")
        return 2
    if not {"name", "status"} <= set(fields):
        print(f"ERROR not a Nextflow trace with 'name' and 'status' columns; found {fields}")
        return 2

    unresolved, retried = summarise(rows)
    counts = Counter(r["status"] for r in rows)
    print("tasks: " + (", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "none finished yet"))
    print(f"last update: {human(max(age, 0))} ago")

    if unresolved:
        print(f"\nunresolved failures: {len(unresolved)}")
        for row in unresolved:
            print(f"  {row['name']}  exit={row.get('exit', '?')}  work={row.get('workdir') or row.get('hash', '?')}")
    if retried:
        print("\nfailed, then succeeded on retry: " + ", ".join(f"{k} x{v}" for k, v in retried.most_common()))

    groups = defaultdict(list)
    for row in rows:
        if row["status"] == "COMPLETED":
            groups[process_of(row)].append(row)
    stats = []
    for name, members in groups.items():
        times = [t for t in (seconds(r.get("realtime")) for r in members) if t is not None]
        peaks = [(p, size(r.get("memory"))) for r in members if (p := size(r.get("peak_rss"))) is not None]
        peak, requested = max(peaks, default=(None, None), key=lambda x: x[0])
        stats.append((sum(times), name, len(members), max(times, default=0), peak, requested))
    if stats:
        print("\nprocess | tasks | total time | longest | peak memory (share of request)")
        for total, name, count, longest, peak, requested in sorted(stats, reverse=True, key=lambda s: s[0])[: args.top]:
            memory = "?" if peak is None else f"{peak / SIZE['GB']:.2f} GB"
            if peak is not None and requested:
                memory += f" ({100 * peak / requested:.0f}%)"
            print(f"{name} | {count} | {human(total)} | {human(longest)} | {memory}")
    return 1 if unresolved else 0


if __name__ == "__main__":
    sys.exit(main())
