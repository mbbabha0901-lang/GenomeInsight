from collections import Counter
from utils import load_sequence


def kmer_analysis(k=3):
    record = load_sequence()
    sequence = str(record.seq)

    kmers = [sequence[i:i+k] for i in range(len(sequence)-k+1)]
    counts = Counter(kmers)

    print("=" * 50)
    print(f"Top 10 {k}-mers")
    print("=" * 50)

    for kmer, count in counts.most_common(10):
        print(f"{kmer} : {count}")


if __name__ == "__main__":
    kmer_analysis()