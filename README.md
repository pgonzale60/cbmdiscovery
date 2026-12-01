<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/nf-core-cbmdiscovery_logo_dark.png">
    <img alt="nf-core/cbmdiscovery" src="docs/images/nf-core-cbmdiscovery_logo_light.png">
  </picture>
</h1>

[![Open in GitHub Codespaces](https://img.shields.io/badge/Open_In_GitHub_Codespaces-black?labelColor=grey&logo=github)](https://github.com/codespaces/new/nf-core/cbmdiscovery)
[![GitHub Actions CI Status](https://github.com/nf-core/cbmdiscovery/actions/workflows/nf-test.yml/badge.svg)](https://github.com/nf-core/cbmdiscovery/actions/workflows/nf-test.yml)
[![GitHub Actions Linting Status](https://github.com/nf-core/cbmdiscovery/actions/workflows/linting.yml/badge.svg)](https://github.com/nf-core/cbmdiscovery/actions/workflows/linting.yml)[![AWS CI](https://img.shields.io/badge/CI%20tests-full%20size-FF9900?labelColor=000000&logo=Amazon%20AWS)](https://nf-co.re/cbmdiscovery/results)[![Cite with Zenodo](http://img.shields.io/badge/DOI-10.5281/zenodo.XXXXXXX-1073c8?labelColor=000000)](https://doi.org/10.5281/zenodo.XXXXXXX)
[![nf-test](https://img.shields.io/badge/unit_tests-nf--test-337ab7.svg)](https://www.nf-test.com)

[![Nextflow](https://img.shields.io/badge/version-%E2%89%A526.04.0-green?style=flat&logo=nextflow&logoColor=white&color=%230DC09D&link=https%3A%2F%2Fnextflow.io)](https://www.nextflow.io/)
[![nf-core template version](https://img.shields.io/badge/nf--core_template-4.1.1.dev0-green?style=flat&logo=nfcore&logoColor=white&color=%2324B064&link=https%3A%2F%2Fnf-co.re)](https://github.com/nf-core/tools/releases/tag/4.1.1.dev0)
[![run with conda](http://img.shields.io/badge/run%20with-conda-3EB049?labelColor=000000&logo=anaconda)](https://docs.conda.io/en/latest/)
[![run with docker](https://img.shields.io/badge/run%20with-docker-0db7ed?labelColor=000000&logo=docker)](https://www.docker.com/)
[![run with singularity](https://img.shields.io/badge/run%20with-singularity-1d355c.svg?labelColor=000000)](https://sylabs.io/docs/)
[![Launch on Seqera Platform](https://img.shields.io/badge/Launch%20%F0%9F%9A%80-Seqera%20Platform-%234256e7)](https://cloud.seqera.io/launch?pipeline=https://github.com/nf-core/cbmdiscovery)

[![Get help on Slack](http://img.shields.io/badge/slack-nf--core%20%23cbmdiscovery-4A154B?labelColor=000000&logo=slack)](https://nfcore.slack.com/channels/cbmdiscovery)[![Follow on Bluesky](https://img.shields.io/badge/bluesky-%40nf__core-1185fe?labelColor=000000&logo=bluesky)](https://bsky.app/profile/nf-co.re)[![Follow on Mastodon](https://img.shields.io/badge/mastodon-nf__core-6364ff?labelColor=FFFFFF&logo=mastodon)](https://mstdn.science/@nf_core)[![Watch on YouTube](http://img.shields.io/badge/youtube-nf--core-FF0000?labelColor=000000&logo=youtube)](https://www.youtube.com/c/nf-core)

## Introduction

**nf-core/cbmdiscovery** finds programmed DNA elimination (PDE) break sites and the chromosome breakage motif (CBM) around them from whole-genome sequencing reads, without a reference genome. It takes Illumina or PacBio HiFi reads from somatic tissue. It recovers junctions where a new telomere was added to non-telomeric sequence, reconstructs the unbroken germline sequence from reads that span the junction, and searches the break windows for a shared motif.

1. Convert BAM input to FASTQ ([`samtools`](https://www.htslib.org/)).
2. Read QC ([`FastQC`](https://www.bioinformatics.babraham.ac.uk/projects/fastqc/)).
3. Fish reads carrying telomeric repeat and build candidate somatic anchors at the telomere junction (`FISHTELOMERICANCHORS`).
4. Bait germline read-through reads with k-mers from each anchor, reconstruct the germline junction, and classify each locus (`PDE_BREAK_SITE`, `LOW_COHERENCE_JUNCTION`, native telomere, satellite array and others) (`BAITGERMLINEJUNCTIONS`).
5. Grid search for the core motif in 600 bp break windows ([`MEME`](https://meme-suite.org/)) (`MEMECOREGRID`).
6. Mask the core motif, search for an auxiliary motif and profile the spacing between the two (`BIPARTITEPROFILER`).
7. Summarise QC and run metrics ([`MultiQC`](http://multiqc.info/)).

## Usage

> [!NOTE]
> If you are new to Nextflow and nf-core, please refer to [this page](https://nf-co.re/docs/get_started/environment_setup/overview) on how to set-up Nextflow. Make sure to [test your setup](https://nf-co.re/docs/get_started/run-your-first-pipeline) with `-profile test` before running the workflow on actual data.

First, prepare a samplesheet with one row per sample:

`samplesheet.csv`:

```csv
sample,species,tolid,platform,reads_1,reads_2
CEW1,Oscheius_tipulae,nxOscTipu1,illumina,CEW1_1.fastq.gz,CEW1_2.fastq.gz
```

`sample`, `platform` (`illumina` or `hifi`) and `reads_1` are required. `reads_1` can be FASTQ or BAM; `reads_2` is for paired-end FASTQ. `species`, `tolid` and `specimen_id` are optional labels.

Now, you can run the pipeline using:

```bash
nextflow run pgonzale60/nf-core-cbmdiscovery -r v1.0.0 \
   -profile <docker/singularity/.../institute> \
   --input samplesheet.csv \
   --outdir <OUTDIR>
```

> [!WARNING]
> Please provide pipeline parameters via the CLI or Nextflow `-params-file` option. Custom config files including those provided by the `-c` Nextflow option can be used to provide any configuration _**except for parameters**_; see [docs](https://nf-co.re/docs/running/run-pipelines#using-parameter-files).

Key options are the telomere repeat (`--telomere_repeat`, default `TTAGGC`) and the read-support thresholds (`--min_telo_reads`, `--min_germ_reads`). For more details, please refer to the [usage documentation](docs/usage.md) and [`nextflow_schema.json`](nextflow_schema.json).

## Pipeline output

Each sample gets a junction catalogue (`*.junction_catalog.tsv`), 600 bp break windows, the core and auxiliary motifs, and a Markdown discovery report. See the [output documentation](docs/output.md) for every file and column.

## Known limitations

These were measured on _Oscheius tipulae_ CEW1 (Illumina, 245×) against the 25 break sites mapped by END-seq.

- **Repeated break sites are merged.** Identical break windows at several chromosome ends collapse into one locus (`collapsed_copies`). Placing such a call on a reference gives one sequence family, not one site.
- **Some calls are not break sites.** Of 27 `PDE_BREAK_SITE` and `LOW_COHERENCE_JUNCTION` calls, 15 fell on END-seq sites, 1 had weak END-seq signal and 11 had none. Most of the 11 lie in repeats shared between chromosome ends. Their telomeric read support (15–56 reads) overlaps that of true sites in repeated families, so no `c_telo`, `c_germ` or `coherence` cutoff removes them without losing real sites. Treat calls as candidates and confirm them with independent evidence (END-seq, the motif, long reads).
- **A missing call is not a missing site.** CEW1 recovered 21 of the 25 sites. Do not infer that a site is absent, or estimate how often it is used, from cbmdiscovery output alone.

## Credits

nf-core/cbmdiscovery was originally written by Pablo M. Gonzalez de la Rosa.

## Contributions and Support

If you would like to contribute to this pipeline, please see the [contributing guidelines](docs/CONTRIBUTING.md). Questions and bug reports go to [GitHub issues](https://github.com/pgonzale60/nf-core-cbmdiscovery/issues).

## Citations

If you use nf-core/cbmdiscovery for your analysis, please cite it using the metadata in [`CITATION.cff`](CITATION.cff).

An extensive list of references for the tools used by the pipeline can be found in the [`CITATIONS.md`](CITATIONS.md) file.

You can cite the `nf-core` publication as follows:

> **The nf-core framework for community-curated bioinformatics pipelines.**
>
> Philip Ewels, Alexander Peltzer, Sven Fillinger, Harshil Patel, Johannes Alneberg, Andreas Wilm, Maxime Ulysse Garcia, Paolo Di Tommaso & Sven Nahnsen.
>
> _Nat Biotechnol._ 2020 Feb 13. doi: [10.1038/s41587-020-0439-x](https://dx.doi.org/10.1038/s41587-020-0439-x).
