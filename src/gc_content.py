from Bio import SeqIO

file_path = "../data/sample.fasta"

for record in SeqIO.parse(file_path, "fasta"):
    sequence = str(record.seq).upper()

    gc = sequence.count("G") + sequence.count("C")
    gc_percent = (gc / len(sequence)) * 100

    print("Sequence ID:", record.id)
    print(f"GC Content: {gc_percent:.2f}%")