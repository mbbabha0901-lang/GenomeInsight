from Bio import SeqIO

file_path = "../data/sample.fasta"

for record in SeqIO.parse(file_path, "fasta"):

    sequence = str(record.seq).upper()

    A = sequence.count("A")
    T = sequence.count("T")
    G = sequence.count("G")
    C = sequence.count("C")

    print("Sequence ID:", record.id)
    print("A =", A)
    print("T =", T)
    print("G =", G)
    print("C =", C)