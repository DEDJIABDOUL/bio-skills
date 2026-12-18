# Metagenomics

## Design traps

- **Negative controls** (extraction and PCR blanks) and a mock community in every batch. In low-biomass samples, contamination can be the entire signal.
- Extraction kit, primer region and storage shift the profile as much as biology does. Never compare across them without a shared control.
- Record antibiotics, diet, age, medication and cage: cage-mates share microbes, so the cage is often the unit.

## 16S and ITS amplicons

Standard route: nf-core/ampliseq, QIIME 2 or DADA2.

- Remove primers completely before denoising.
- Run DADA2 **per sequencing run** (the error model is run-specific), then merge tables with identical trimming.
- Check that truncated reads still overlap. ITS length varies, so do not truncate it to a fixed length.
- Match the classifier to the region, and record the database release. Short 16S reads usually support genus, rarely species.

## Shotgun

Standard route: nf-core/taxprofiler for profiles, nf-core/mag for genomes.

- Remove host reads first. For human samples this is also a **privacy** step before any sharing.
- k-mer classifiers report many false low-abundance taxa. Set a confidence threshold, a minimum abundance and, for key taxa, check coverage across the genome.
- Results depend on the database: what is missing from it is missed or misassigned. Report the unclassified fraction.
- Assembled genomes: above 90% complete and under 5% contaminated is the usual high-quality threshold, with rRNA and tRNA genes also required by MIMAG.

## Statistics

- Counts are **compositional**: one taxon rising lowers the share of all others. Use methods built for it (ANCOM-BC, ALDEx2, centred log-ratio) and confirm with a second one, since they often disagree.
- Uneven depth biases richness. Rarefy or model depth for alpha diversity, and state which.
- PERMANOVA also reacts to unequal dispersion: run a dispersion test beside it, and restrict permutations for repeated samples.
- Identify contaminants using the blanks (decontam), and list what was removed.

## Interpretation limits

- Relative abundance is not absolute load. That needs qPCR, spike-ins or cell counts.
- DNA shows presence, not activity or viability. Function predicted from 16S is a guess about genes.
- Association with a phenotype is not causation.
