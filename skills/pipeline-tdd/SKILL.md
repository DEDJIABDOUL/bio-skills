---
name: pipeline-tdd
description: Test-first development for bioinformatics pipelines and analysis code, using tiny fixtures with planted truth. Use when adding or changing a pipeline step, parser or statistical analysis, writing nf-test or pytest/testthat tests, or building test data.
---

# Pipeline TDD

Red, then green, one slice at a time. The bio-specific problem is the **oracle**: how do you know the right answer? "It ran" and "the output matches last time" do not tell you.

## Choose an oracle

Take the strongest one available:

1. **Planted truth**: simulate data holding a known answer (a variant at a known position, 50 genes at fold change 4) and assert that it is recovered.
2. **Null truth**: permute labels or simulate no effect, and assert that p-values look uniform and the false-positive rate is near nominal. Required for any statistical step.
3. **Hand-computed case**: five reads, three intervals, counted on paper.
4. **Reference material**: GIAB truth sets, ERCC or SIRV spike-ins, scored by precision and recall.
5. **Invariants**: reads are accounted for between steps; shuffling input order or renaming samples leaves results unchanged.
6. **Independent tool**: a second implementation agrees within a stated tolerance.
7. **Snapshot**: detects change, never correctness. Use it only on top of one of the above.

An expected value produced by the code under test proves nothing.

## Fixtures

Keep the suite under a few minutes on a laptop: a small contig slice as the genome, a few thousand reads, a fixed seed. Commit the generating script with the fixture. Use synthetic or openly licensed data, never patient data.

Include every hostile case the step can meet: empty sample, one read, zero variants, a sample name with a dash or a leading digit, single-end beside paired-end, a feature on the reverse strand, a feature at contig position 1.

## Seams

Agree with the user which seams to test. Usual set: each custom parser or function; each step's inputs to outputs; the whole graph on the tiny dataset. Trust published tools internally, and test **your use** of them (flags, strandedness, coordinates).

## The loop

1. Write one test with its oracle. Run it and see it fail for the expected reason.
2. Write just enough code to pass.
3. Break the code on purpose (wrong strand, off-by-one) and confirm that the test goes red. Restore it.
4. Next slice. The first slice goes end to end on one sample, however crude.

## Comparing outputs

Byte equality fails on timestamps, headers, thread order and floats. Compare content: sorted records without headers, variant sets after normalisation, numbers within a stated tolerance.

Done when every custom step has an oracle ranked 1 to 6, statistical steps have a null test, and the full graph passes on the tiny dataset from a clean cache.
