from utils import load_sequence


def find_orfs(min_length=30):
    """
    Find Open Reading Frames (ORFs) in a DNA sequence.
    """

    record = load_sequence()
    sequence = str(record.seq).upper()

    start_codon = "ATG"
    stop_codons = ["TAA", "TAG", "TGA"]

    print("=" * 50)
    print("Open Reading Frames (ORFs)")
    print("=" * 50)

    found = False

    for i in range(len(sequence) - 2):

        # Look for start codon
        if sequence[i:i + 3] == start_codon:

            # Search for stop codon in the same reading frame
            for j in range(i + 3, len(sequence) - 2, 3):

                codon = sequence[j:j + 3]

                if codon in stop_codons:

                    length = (j + 3) - i

                    if length >= min_length:

                        print(f"Start Position : {i + 1}")
                        print(f"Stop Position  : {j + 3}")
                        print(f"Length         : {length} bp")
                        print(f"Sequence       : {sequence[i:j+3]}")
                        print("-" * 50)

                        found = True

                    # Stop searching after first stop codon
                    break

    if not found:
        print("No ORFs found with the specified minimum length.")


if __name__ == "__main__":
    find_orfs()