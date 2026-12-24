"""Generate small synthetic HiFi and Illumina read sets with known PDE break sites."""

import gzip
import random
from pathlib import Path

TELOMERE = "TTAGGC"
CORE_MOTIF = "GATGCAACTGCGTACC"
AUXILIARY_MOTIF = "CCGTTAACGTCA"
N_BREAK_SITES = 10
N_NATIVE_TELOMERES = 2
FLANK = 600


def revcomp(seq):
    return seq.translate(str.maketrans("ACGT", "TGCA"))[::-1]


def random_seq(rng, length):
    return "".join(rng.choices("ACGT", k=length))


def write_fastq(path, reads):
    # mtime=0 and an empty name keep the compressed files identical between runs.
    with path.open("wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as out:
        for name, seq in reads:
            out.write(f"@{name}\n{seq}\n+\n{'I' * len(seq)}\n".encode())


def make_loci(rng):
    """Return (retained, eliminated) flanks; native telomeres have no eliminated flank."""
    loci = []
    for _ in range(N_BREAK_SITES):
        # The core motif ends 15 bp before the break and the auxiliary motif starts 20 bp after it.
        # The bases around the break share nothing with TTAGGC, so its position is unambiguous.
        retained = random_seq(rng, FLANK - 31) + CORE_MOTIF + random_seq(rng, 13) + "CA"
        eliminated = "C" + random_seq(rng, 19) + AUXILIARY_MOTIF + random_seq(rng, FLANK - 32)
        loci.append((retained, eliminated))
    for _ in range(N_NATIVE_TELOMERES):
        loci.append((random_seq(rng, FLANK - 2) + "CA", None))
    return loci


def hifi_reads(rng, loci):
    reads = []
    for retained, eliminated in loci:
        # Native telomeres are germline only, so they get germline coverage.
        n_telomeric = 8 if eliminated else 5
        molecules = [
            retained[rng.randrange(0, 100) :] + TELOMERE * rng.randrange(30, 40) for _ in range(n_telomeric)
        ]
        if eliminated:
            molecules += [retained[rng.randrange(0, 100) :] + eliminated for _ in range(5)]
        reads += [rng.choice((seq, revcomp(seq))) for seq in molecules]
    rng.shuffle(reads)
    return [(f"hifi_{i}", seq) for i, seq in enumerate(reads, 1)]


def illumina_pairs(rng, loci, read_len=150, insert=350):
    pairs = []
    for retained, eliminated in loci:
        templates = [(retained + TELOMERE * 60, range(-300, -240, 4))]
        if eliminated:
            templates.append((retained + eliminated, range(-320, 0, 8)))
        for template, offsets in templates:
            for offset in offsets:
                fragment = template[FLANK + offset : FLANK + offset + insert]
                if rng.random() < 0.5:
                    fragment = revcomp(fragment)
                pairs.append((fragment[:read_len], revcomp(fragment)[:read_len]))
    rng.shuffle(pairs)
    names = [f"illumina_{i}" for i in range(1, len(pairs) + 1)]
    return [[(f"{name}/{mate + 1}", pair[mate]) for name, pair in zip(names, pairs)] for mate in (0, 1)]


def main():
    directory = Path(__file__).resolve().parent
    rng = random.Random(131)
    loci = make_loci(rng)
    write_fastq(directory / "hifi.fastq.gz", hifi_reads(rng, loci))
    for mate, reads in enumerate(illumina_pairs(rng, loci), 1):
        write_fastq(directory / f"illumina_R{mate}.fastq.gz", reads)


if __name__ == "__main__":
    main()
