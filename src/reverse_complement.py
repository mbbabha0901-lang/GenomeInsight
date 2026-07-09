from Bio import SeqIO

for record in SeqIO.parse("../data/sample.fasta", "fasta"):

    print("Sequence ID:", record.id)
    print(record.seq.reverse_complement())