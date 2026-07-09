from Bio import SeqIO

def nucleotide_count():

    record = next(SeqIO.parse("../data/sample.fasta", "fasta"))

    sequence = str(record.seq).upper()

    a = sequence.count("A")
    t = sequence.count("T")
    g = sequence.count("G")
    c = sequence.count("C")

    print("=" * 50)
    print("Nucleotide Counts")
    print("=" * 50)
    print("A :", a)
    print("T :", t)
    print("G :", g)
    print("C :", c)
    print("=" * 50)


if __name__ == "__main__":
    nucleotide_count()