---
name: bio-commit
description: Make clean git commits in a bioinformatics repository without leaking data. Use when the user asks to commit, write a commit message, set up .gitignore for omics data, or prepare a branch or pull request.
---

# Bio Commit

Git keeps everything, so a committed patient VCF or 5 GB BAM is an incident. **Screen, then commit.**

## 1. Understand the change

Read `git status` and the full diff. Sort it into logical changes: **one commit, one reason**. Keep these apart, because each affects results differently:

- code that changes results;
- code that does not (refactor, docs, style);
- environment, reference or parameter changes;
- regenerated outputs.

On the default branch, create a branch first unless the user works directly on it.

## 2. Stage and screen

Stage files by name. Then run `scripts/check_staged.py` from this skill's directory, with the repo as working directory. It flags sequence data, large files and common credential formats. It cannot recognise a patient identifier, so read samplesheets and metadata yourself.

Any error stops the commit: unstage the file, add a `.gitignore` rule, and record where the data lives (accession or path, with checksum) in `DATA.md`. If a secret was already committed, tell the user to revoke it: removing it from history is not enough.

Strip notebook outputs unless they are the deliverable, since they can contain data.

## 3. Verify

Run the fast tests. If they fail, say so instead of committing.

## 4. Message

```
fix(count): use reverse strand for dUTP libraries

featureCounts ran with -s 1, so most reads were unassigned.

Results: changed. Assignment 9% -> 71% on the test data; rerun all DE tables.
```

Follow the repo's existing style if it has one; otherwise `type(step): imperative summary`, with type among `feat fix refactor test docs env data ci`. The body says why. **Every commit that touches code, parameters or versions has a `Results:` line**: `unchanged`, `changed` (what, and what to rerun), or `not checked`.

Commit when the user asked for it. Pushing, force-pushing and rewriting shared history each need their own request.

Done when `git status` shows nothing unexpected and `git show --stat` contains only the intended files.
