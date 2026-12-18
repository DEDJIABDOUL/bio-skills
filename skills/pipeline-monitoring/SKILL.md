---
name: pipeline-monitoring
description: Watch over running bioinformatics pipelines and report on finished ones. Use when launching or following a long Nextflow, Snakemake or SLURM run, checking whether a run is stuck, investigating time, memory, disk or cost, setting up alerts, or tracking quality from run to run.
---

# Pipeline Monitoring

Watch two things: is the run **alive**, and are its results **sane**? Most monitoring covers only the first.

## 1. Before launch

Agree with the user and write in `RUNS.md`:

- expected duration, peak disk and cost, from the one-sample run;
- how often to check, and what deserves an interruption;
- **stop rules**, for example: more than 10% of samples failing, disk above 90%, cost above the budget;
- what you may do alone. By default: observe and report. Cancelling, relaunching or deleting needs the user's agreement.

Make sure that a trace is being written (Nextflow: `trace` in the config) and that the run outlives the terminal.

## 2. While it runs

Space the checks according to the length of the run: minutes at first, when setup errors appear, then much further apart. Use the harness's background or scheduling features rather than blocking.

Each check:

1. **Progress**: run `scripts/trace_report.py <trace.txt>` from this skill's directory (Nextflow), or read `.snakemake/log/` and the `steps done` count.
2. **Scheduler**: `squeue --me`, with the reason for pending jobs; `sacct -j <id> --format=JobID,State,ExitCode,Elapsed,MaxRSS,ReqMem` for finished ones.
3. **Disk**: free space **and** quota, on the working directory and the results.
4. **Early quality**: the first completed samples against the QC gates. Stopping at sample 3 is better than discovering the problem at sample 300.

**Quiet is not stuck.** A long alignment writes nothing for hours. Before calling a run stuck, check that the process uses CPU or that its files grow, and compare with the expected duration.

| Sign | Likely cause |
|---|---|
| Everything pending | resource request too large, account or partition limit |
| Same task retried | real need above the limit, or a bad input |
| Many failures within seconds | environment, container or path |
| CPU low, time long | slow disk or network |
| One sample far slower | unusual depth or contamination |
| Whole run halts | disk full, quota, engine killed |

Report in a few lines: done, running, failed, estimated end, quality so far, decision needed. Report immediately when a stop rule is hit. For a failure, call the Skill tool with "bio-skills:diagnosing-pipelines".

## 3. After the run

- **Complete?** Count outputs against the samplesheet, and name every missing sample. An ignored failure can leave a run "successful" with samples absent.
- **Sane?** Read the MultiQC report and list the outliers.
- **Efficient?** Compare requested and used memory. Lower a request only with a margin, and based on the largest sample.
- **Recorded?** Complete `RUNS.md` with duration, peak memory, failures, retries and verdict.

## 4. From run to run

For a recurring pipeline, append the key QC metrics of each run to a versioned table. Alert on **drift** against past runs, not only on fixed limits: a mapping rate moving slowly from 92% to 84% passes every threshold. Include a control sample in each batch; if it moves, the process changed, not the biology.

Nextflow can notify by email at completion (`-N <address>`, if the machine can send mail). Alerts carry run names and counts, never patient identifiers.

Done when every sample is accounted for and the user has received the final report.
