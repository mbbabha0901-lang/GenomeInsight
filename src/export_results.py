from utils import load_sequence


def export_results():
    record = load_sequence()

    sequence = str(record.seq)

    length = len(sequence)

    gc = (sequence.count("G") + sequence.count("C")) / length * 100

    output_file = "../output/results.txt"

    with open(output_file, "w") as file:
        file.write("GenomeInsight Analysis Report\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Sequence ID : {record.id}\n")
        file.write(f"Description : {record.description}\n")
        file.write(f"Sequence Length : {length} bp\n")
        file.write(f"GC Content : {gc:.2f}%\n\n")

        file.write("First 100 Bases:\n")
        file.write(sequence[:100] + "\n")

    print("=" * 50)
    print("Analysis exported successfully!")
    print(f"Saved to: {output_file}")
    print("=" * 50)


if __name__ == "__main__":
    export_results()
