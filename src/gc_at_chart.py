from Bio import SeqIO
import matplotlib.pyplot as plt

# Read FASTA file
record = next(SeqIO.parse("../data/sample.fasta", "fasta"))
sequence = str(record.seq)

# Calculate nucleotide counts
A = sequence.count("A")
T = sequence.count("T")
G = sequence.count("G")
C = sequence.count("C")

# Calculate percentages
total = len(sequence)
gc_percent = ((G + C) / total) * 100
at_percent = ((A + T) / total) * 100

# Data for plotting
labels = ["GC Content", "AT Content"]
values = [gc_percent, at_percent]

# Create bar chart
plt.figure(figsize=(6, 5))
plt.bar(labels, values)

# Add percentage labels
for i, value in enumerate(values):
    plt.text(i, value + 1, f"{value:.2f}%", ha="center")

plt.title("GC vs AT Content")
plt.ylabel("Percentage (%)")
plt.ylim(0, 100)

# Save chart
plt.savefig("../output/gc_at_chart.png", dpi=300)

# Display chart
plt.show()

# Print values in terminal
print(f"GC Content: {gc_percent:.2f}%")
print(f"AT Content: {at_percent:.2f}%")