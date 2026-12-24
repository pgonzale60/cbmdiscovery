# Synthetic smoke test

Reads for `-profile test`, written by `python3 generate.py`. They contain no sampled biological
reads and are distributed under the repository's MIT license.

Both samples, `synthetic_hifi` and `synthetic_illumina`, come from the same 12 random loci:
10 PDE break sites and 2 native germline telomeres. Every break site carries the core motif
`GATGCAACTGCGTACC`, ending 15 bp before the break, and the auxiliary motif `CCGTTAACGTCA`,
starting 20 bp after it.

For each sample the junction catalog should list 10 `PDE_BREAK_SITE` and 2
`GERMLINE_NATIVE_TELOMERE` loci, and the core motif consensus should be `GATGCAACTGCGTACC`.
