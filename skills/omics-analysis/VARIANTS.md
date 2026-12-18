# Variant Calling

Research guidance only. Clinical classification and reporting belong to a qualified laboratory and clinician.

## Design traps

- Cases and controls sequenced with different kits or centres yield false associations. Restrict to shared targets and call jointly.
- Somatic calling without a matched normal leaves many rare germline variants in the results.
- Depth sets the detectable allele fraction. Mosaic, subclonal and circulating DNA need high depth, usually with UMIs.

## Pipeline

Standard route: nf-core/sarek, or GATK best practices.

- Set correct read groups (sample, library, lane). Duplicates are marked per library.
- Amplicon data: trim primers and **do not** mark duplicates by position.
- Germline: DeepVariant or HaplotypeCaller with gVCFs, then joint genotyping. VQSR needs many samples; use hard filters or another model for small cohorts.
- Somatic: Mutect2 with matched normal, panel of normals and population frequencies, then contamination and orientation-bias filters. A second caller helps on difficult samples.
- Structural and copy-number variants need dedicated callers. Long reads find far more structural variants.
- Normalise before annotating with VEP or similar. Record the transcript set (MANE Select for human) and all database versions.

## QC gates

| Check | Suspicious |
|---|---|
| Coverage | uneven over the targets, not only a low mean |
| Contamination | above about 2 to 3% (lower for low-fraction somatic work) |
| Ti/Tv | far from about 2.0 to 2.1 (genome) or about 3 (exome) |
| Het/hom ratio, call count | outlier against the cohort or ancestry |
| Sex and relatedness | disagrees with metadata |
| C>T excess at low fraction | FFPE damage |
| GIAB sample | precision or recall below the published range |

Look at key variants in IGV. Suspect those supported by one strand, read ends only, low MAPQ, or homopolymers.

## Interpretation limits

- "Not called" differs from "absent": check the callable regions.
- Absence from population databases may reflect under-represented ancestry.
- Prediction scores are supporting evidence, not proof of pathogenicity.
- Association needs ancestry and relatedness in the model, and genome-wide thresholds.
- Genomes identify people and their relatives. Keep to the consent, and agree beforehand how incidental findings are handled.
