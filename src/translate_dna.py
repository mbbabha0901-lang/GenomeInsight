from Bio import SeqIO
from Bio.Seq import Seq

def translate_dna():

    record = next(SeqIO.parse("../data/sample.fasta", "fasta"))

    sequence = record.seq

    # Trim sequence so its length is a multiple of 3
    trimmed_sequence = sequence[:len(sequence) - len(sequence) % 3]

    protein = trimmed_sequence.translate()

    print("=" * 50)
    print("Protein Translation (First 100 Amino Acids)")
    print("=" * 50)
    print(protein[:100])
    print("=" * 50)


if __name__ == "__main__":
    translate_dna()