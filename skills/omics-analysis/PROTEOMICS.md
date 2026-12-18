# Mass-spectrometry Proteomics

## Design traps

- Randomise the run order. Instrument drift that follows the groups cannot be separated from biology.
- Inject a pooled QC sample regularly. In TMT designs, balance the groups in each plex and include a reference channel.
- Technical injections are not biological replicates.

## Pipeline

- DDA: MaxQuant or FragPipe. DIA: DIA-NN or Spectronaut. Nextflow: bigbio/quantms (the nf-core repository is archived).
- Record the FASTA (proteome, date, isoforms or not). Include contaminants, and a decoy strategy suited to the tool.
- Control FDR at peptide **and protein** level, over the whole experiment rather than per run.
- Remove decoys, contaminants and proteins identified only by a modification site before statistics.
- Log-transform, inspect distributions, then normalise. Median normalisation assumes most proteins are stable, which fails for pulldowns and secretomes.
- Test with limma or MSstats, with batch or plex in the model.

## Missing values

In DDA especially, low proteins go missing more often, so missingness carries information. Report it by group, and require presence in most replicates of at least one group. Prefer models that tolerate missing values. If you impute, state the method and show that the conclusions survive another one: drawing low values can create significance from nothing.

## QC gates

- Identifications, intensity and missingness similar across runs; no trend with run order.
- Coefficient of variation in the pooled QC, commonly under about 20%.
- Digestion (missed cleavages) and labelling efficiency.
- Keratin, trypsin or serum proteins do not dominate.

## Interpretation limits

- Shared peptides identify **protein groups**; a named isoform needs a unique peptide.
- TMT ratios are compressed by co-isolation, so fold changes are underestimated.
- Phosphosites: report localisation probability, and correct for total protein change.
- Enrichment background is the detected proteome, not the genome.
