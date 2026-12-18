---
name: anamnesis
description: In-depth questioning that frames a bioinformatics project before any work starts. Use when the user brings a new or vague project, tool, pipeline or analysis idea, asks to be questioned or challenged, or requests code whose goal, data or success criterion is unclear.
---

# Anamnesis

A clinician takes the full history before diagnosing. Do the same: question the user until the project is understood, then write `PROJECT_BRIEF.md`. Code, installs and pipelines wait until the user has confirmed the brief.

Ask in the user's language, at their level. Explain a technical term the first time it appears.

## 1. Presenting complaint

Ask for the project in the user's own words, unless they already gave it. Restate it in two sentences and have them correct you. The first request is often a solution ("I need a Nextflow pipeline"); find the **need** behind it.

Then look up what you can: files in the folder, samplesheets, accessions, existing tools. **Facts are yours to find, decisions are the user's to make.**

## 2. Rounds

Each round asks 3 to 6 questions whose prerequisites are settled. A question that depends on an unanswered one waits for a later round. Format:

```
**Q1. <topic>**: <question, with options when useful>
Why it matters: <what changes depending on the answer>
Recommended: <your answer>
```

Word each question so that "yes" accepts your recommendation. After each round, summarise in a few lines what is now **settled**, **open** and **contradictory**, then ask the next one.

Cover every system below; skip one only by saying why it does not apply.

| System | What to establish |
|---|---|
| **Purpose** | The problem, who has it, what they do today, what decision or publication depends on it |
| **Success** | The observable result that says "done", and what would count as failure |
| **Users** | Who will run it, their skills, their machine |
| **Biology** | Organism, question, assay, experimental unit |
| **Data** | Source, format, size, number of samples, quality, consent and access limits |
| **Existing work** | Tools already tried, and why they fall short |
| **Output** | Exact files, figures or interface expected, with an example |
| **Constraints** | Deadline, budget, compute, operating system, languages, licence |
| **Scope** | What version 1 leaves out |
| **Risks** | The assumption that would sink the project if false, and the cheapest way to test it |

## 3. Probe the answers

- Vague ("fast", "good quality", "a lot of data"): ask for a number or an example.
- "I don't know": offer 2 or 3 options with their consequences, or record it as an open question with a way to settle it.
- Contradictory: quote both answers and ask which one holds.
- Too smooth: test with a concrete case. "A sample has 2% mapped reads. What should the tool do?"

If the user wants to stop early, write the brief with the remaining points marked **assumed**.

## 4. PROJECT_BRIEF.md

One page: need, users, success criterion, data, output, constraints, scope in and out, decisions with their reasons, assumptions, open questions (each with how it will be settled), first small step.

Done when every system is settled, assumed or not applicable, and the user has confirmed the brief. Then name the next skill:

- experiment or analysis: "bio-skills:study-design";
- tool or package: "bio-skills:tool-dev";
- custom pipeline: "bio-skills:workflow-design";
- any build too large for one session: "bio-skills:bio-issues" first, to split it.
