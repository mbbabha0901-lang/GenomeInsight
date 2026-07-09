from Bio import SeqIO

file_path = "../data/sample.fasta"

for record in SeqIO.parse(file_path, "fasta"):
    length = len(record.seq)

    print("Sequence ID:", record.id)
    print("Sequence Length:", length, "bp")

    if length < 1000:
        print("Short sequence")
    elif length < 5000:
        print("Medium sequence")
    else:
        print("Long sequence")

    print("-" * 50)