from collections import Counter
from utils import load_sequence


def kmer_analysis(k=3):
    record = load_sequence()

    sequence = str(record.seq).upper()

    kmers = []

    for i in range(len(sequence) - k + 1):
        kmers.append(sequence[i:i+k])

    counts = Counter(kmers)

    print("=" * 60)
    print(f"{k}-MER ANALYSIS")
    print("=" * 60)

    print(f"Total {k}-mers : {len(kmers)}")
    print()

    print("Top 20 most frequent k-mers")
    print("-" * 60)

    for kmer, count in counts.most_common(20):
        print(f"{kmer:<10} {count}")

    print("=" * 60)


if __name__ == "__main__":
    kmer_analysis()