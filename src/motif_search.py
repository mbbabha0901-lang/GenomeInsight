from Bio import SeqIO

def motif_search():

    record = next(SeqIO.parse("../data/sample.fasta", "fasta"))

    sequence = str(record.seq).upper()

    motif = input("Enter motif to search (e.g., ATG): ").upper()

    positions = []

    start = 0

    while True:
        pos = sequence.find(motif, start)

        if pos == -1:
            break

        positions.append(pos + 1)  # 1-based position
        start = pos + 1

    print("=" * 50)
    print("Motif Search Results")
    print("=" * 50)

    if positions:
        print(f"Motif '{motif}' found at positions:")
        print(positions)
        print(f"Total occurrences: {len(positions)}")
    else:
        print(f"Motif '{motif}' not found.")

    print("=" * 50)


if __name__ == "__main__":
    motif_search()