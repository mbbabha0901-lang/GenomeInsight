from read_fasta import read_fasta
from sequence_length import sequence_length
from nucleotide_count import nucleotide_count
from gc_content import gc_content
from reverse_complement import reverse_complement
from translate_dna import translate_dna
from motif_search import motif_search

def menu():
    while True:
        print("\n" + "=" * 60)
        print("         GenomeInsight Bioinformatics Toolkit")
        print("=" * 60)
        print("1. Read FASTA File")
        print("2. Sequence Length")
        print("3. Nucleotide Count")
        print("4. GC Content")
        print("5. Reverse Complement")
        print("6. DNA Translation")
        print("7. Motif Search")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":
            read_fasta()

        elif choice == "2":
            sequence_length()

        elif choice == "3":
            nucleotide_count()

        elif choice == "4":
            gc_content()

        elif choice == "5":
            reverse_complement()

        elif choice == "6":
            translate_dna()

        elif choice == "7":
            motif_search()

        elif choice == "8":
            print("\nThank you for using GenomeInsight!")
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 8.")

if __name__ == "__main__":
    menu()