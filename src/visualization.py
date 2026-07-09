from Bio import SeqIO
import matplotlib.pyplot as plt

# Read FASTA file
record = next(SeqIO.parse("../data/sample.fasta", "fasta"))

sequence = str(record.seq)

# Count nucleotides
counts = {
    "A": sequence.count("A"),
    "T": sequence.count("T"),
    "G": sequence.count("G"),
    "C": sequence.count("C")
}

# Create bar chart
plt.figure(figsize=(8, 5))
plt.bar(counts.keys(), counts.values())

plt.title("Nucleotide Composition of BRCA1")
plt.xlabel("Nucleotide")
plt.ylabel("Count")

plt.grid(axis="y", linestyle="--", alpha=0.5)

# Save graph
plt.savefig("../output/nucleotide_composition.png", dpi=300)

# Display graph
plt.show()