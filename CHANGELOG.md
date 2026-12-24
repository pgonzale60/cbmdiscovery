# cbmdiscovery: Changelog

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### `Added`

- Small synthetic HiFi and Illumina dataset for `-profile test`, in `tests/fixtures/smoke`.
- Relative read paths in the samplesheet can now be relative to the samplesheet, as well as to the launch directory.

### `Fixed`

- `-profile test` pointed at a viralrecon samplesheet that this pipeline cannot read.

## v1.0.0 - [2026-12-01]

Initial release of cbmdiscovery, built on the [nf-core](https://nf-co.re/) pipeline template. It is not an nf-core pipeline.

### `Added`

- Reference-free discovery of PDE break sites from Illumina or PacBio HiFi reads (FASTQ or BAM): telomeric anchor fishing, germline junction baiting and locus classification, core motif grid search with MEME, and auxiliary motif and spacing profiling.
