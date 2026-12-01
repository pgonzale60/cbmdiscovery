# cbmdiscovery: Changelog

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## v1.0.0 - [2026-12-01]

Initial release of cbmdiscovery, built on the [nf-core](https://nf-co.re/) pipeline template. It is not an nf-core pipeline.

### `Added`

- Reference-free discovery of PDE break sites from Illumina or PacBio HiFi reads (FASTQ or BAM): telomeric anchor fishing, germline junction baiting and locus classification, core motif grid search with MEME, and auxiliary motif and spacing profiling.
