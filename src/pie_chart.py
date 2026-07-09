from Bio import SeqIO
import matplotlib.pyplot as plt

# Read FASTA file
record = next(SeqIO.parse("../data/sample.fasta", "fasta"))
sequence = str(record.seq)

# Count nucleotides
counts = [
    sequence.count("A"),
    sequence.count("T"),
    sequence.count("G"),
    sequence.count("C")
]

labels = ["A", "T", "G", "C"]

# Create pie chart
plt.figure(figsize=(6, 6))
plt.pie(
    counts,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Nucleotide Composition of BRCA1")

# Save image
plt.savefig("../output/nucleotide_piechart.png", dpi=300)

# Show chart
plt.show()