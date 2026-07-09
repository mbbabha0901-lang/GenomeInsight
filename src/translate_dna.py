from Bio import SeqIO

file_path = "../data/sample.fasta"

for record in SeqIO.parse(file_path, "fasta"):

    sequence = record.seq

    # Trim sequence to a multiple of 3
    trim_length = len(sequence) - (len(sequence) % 3)
    coding_sequence = sequence[:trim_length]

    protein = coding_sequence.translate()

    print("=" * 50)
    print("Sequence ID :", record.id)
    print("Original DNA Length :", len(sequence))
    print("Translated DNA Length :", len(coding_sequence))
    print("\nProtein Sequence:\n")
    print(protein)