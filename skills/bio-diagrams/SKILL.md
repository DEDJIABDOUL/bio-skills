---
name: bio-diagrams
description: Draw workflow diagrams and bioinformatics schematics. Use for a pipeline diagram, DAG, methods-figure flowchart, data model or samplesheet schema, study design figure, gene or transcript structure, locus map, or sequencing library layout.
---

# Bio Diagrams

A diagram makes **one point**. Write that point as the caption first, then draw only what supports it. Keep the source as text in the repo (`docs/diagrams/`) next to the rendered file.

## Pick the branch

| Need | Use |
|---|---|
| Workflow, decision path, study design | Mermaid `flowchart` |
| Data model: patient, sample, library, run, file | Mermaid `erDiagram` |
| Gene model, locus, library layout, anything **to scale** | SVG from a script (matplotlib, gggenes, Gviz) |
| Measured values | A plot, not a diagram |

## Workflow diagrams

For a pipeline that exists, draw from the code, never from memory. Get the real graph first:

- Nextflow: `nextflow run . -preview -with-dag dag.mmd` (plus the usual profile and parameters)
- Snakemake: `snakemake --rulegraph mermaid-js` (one node per rule; `--dag` shows every job)

Then simplify it for the reader: 5 to 12 nodes, grouped by stage. Show:

- the **tool** in each step and the **format** on each edge;
- where work is per sample and where samples are **gathered**;
- QC gates, and what happens to a sample that fails.

```mermaid
flowchart LR
    reads[/"FASTQ"/] --> trim
    ref[("Genome + GTF")] --> align
    subgraph per_sample["Per sample"]
        trim["Trim<br/>fastp"] -->|FASTQ| align["Align<br/>STAR"]
        align -->|BAM| count["Count<br/>featureCounts"]
    end
    trim -.-> qc["QC report<br/>MultiQC"]
    align -.-> qc
    subgraph cohort["All samples"]
        count -->|counts matrix| de["Differential expression<br/>DESeq2"]
    end
    de --> results[/"Results table"/]
```

Shapes carry meaning: slanted for files, cylinder for references, rectangle for steps. Dotted edges are QC.

## Data models

Take entities and keys from the real samplesheet. Keep patient, sample, library and run as separate entities: merging them hides replicates. State each cardinality.

## Schematics to scale

Generate them from coordinates in a GTF or BED file. Draw the strand direction, a scale bar, and the build and transcript ID. Thick boxes are coding, thin boxes UTR, lines introns. If introns are compressed, say so in the figure.

## Finish

Render it and **look at the image**: `npx -y @mermaid-js/mermaid-cli -i fig.mmd -o fig.png`. Check for clipped labels, crossing edges, legibility at final printed size, and meaning that survives in greyscale.

Done when the rendered image has been viewed and every node and edge matches the code or data.
