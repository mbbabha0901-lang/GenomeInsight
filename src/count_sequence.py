from Bio import SeqIO

file_path = "../data/sample.fasta"

count = 0

for record in SeqIO.parse(file_path, "fasta"):
    count += 1

print("Total number of sequences:", count)