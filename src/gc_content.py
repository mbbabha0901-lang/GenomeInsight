from Bio import SeqIO


def gc_content():
    record = next(SeqIO.parse("../data/sample.fasta", "fasta"))

    sequence = str(record.seq).upper()

    g = sequence.count("G")
    c = sequence.count("C")

    gc = ((g + c) / len(sequence)) * 100

    print("=" * 50)
    print("GC Content")
    print("=" * 50)
    print(f"GC Content : {gc:.2f}%")
    print("=" * 50)


if __name__ == "__main__":
    gc_content()
