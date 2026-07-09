from Bio import SeqIO

# Read FASTA file
record = next(SeqIO.parse("../data/sample.fasta", "fasta"))
sequence = str(record.seq)

# Calculate statistics
length = len(sequence)

A = sequence.count("A")
T = sequence.count("T")
G = sequence.count("G")
C = sequence.count("C")

gc_percent = ((G + C) / length) * 100
at_percent = ((A + T) / length) * 100

# Display in terminal
print("=" * 50)
print("GenomeInsight Statistics Dashboard")
print("=" * 50)

print(f"Sequence ID      : {record.id}")
print(f"Description      : {record.description}")
print(f"Sequence Length  : {length} bp")
print(f"A Count          : {A}")
print(f"T Count          : {T}")
print(f"G Count          : {G}")
print(f"C Count          : {C}")
print(f"GC Content       : {gc_percent:.2f}%")
print(f"AT Content       : {at_percent:.2f}%")

# Save to file
with open("../output/statistics.txt", "w") as file:
    file.write("GenomeInsight Statistics Dashboard\n")
    file.write("=" * 40 + "\n")
    file.write(f"Sequence ID: {record.id}\n")
    file.write(f"Description: {record.description}\n")
    file.write(f"Sequence Length: {length} bp\n")
    file.write(f"A Count: {A}\n")
    file.write(f"T Count: {T}\n")
    file.write(f"G Count: {G}\n")
    file.write(f"C Count: {C}\n")
    file.write(f"GC Content: {gc_percent:.2f}%\n")
    file.write(f"AT Content: {at_percent:.2f}%\n")

print("\nStatistics saved successfully to output/statistics.txt")