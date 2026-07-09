
from Bio import SeqIO

# Path to the FASTA file
file_path = "../data/sample.fasta"

# Read the FASTA file
for record in SeqIO.parse(file_path, "fasta"):
    print("Sequence ID :", record.id)
    print("Description :", record.description)
    print("Sequence Length :", len(record.seq))
    print("First 100 bases :")
    print(record.seq[:100])
    print("-" * 50)