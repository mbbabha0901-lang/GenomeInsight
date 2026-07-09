from Bio import SeqIO

def sequence_length():

    record = next(SeqIO.parse("../data/sample.fasta", "fasta"))

    length = len(record.seq)

    print("=" * 50)
    print("Sequence Length :", length, "bp")
    print("=" * 50)


if __name__ == "__main__":
    sequence_length()