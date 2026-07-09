from Bio import SeqIO

def reverse_complement():

    record = next(SeqIO.parse("../data/sample.fasta", "fasta"))

    reverse_seq = record.seq.reverse_complement()

    print("=" * 50)
    print("Reverse Complement (First 100 Bases)")
    print("=" * 50)
    print(reverse_seq[:100])
    print("=" * 50)


if __name__ == "__main__":
    reverse_complement()