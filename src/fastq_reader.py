from Bio import SeqIO


def read_fastq(file_path="../data/sample.fastq"):
    print("=" * 60)
    print("FASTQ File Reader")
    print("=" * 60)

    for i, record in enumerate(SeqIO.parse(file_path, "fastq"), start=1):
        print(f"\nRead {i}")
        print(f"ID       : {record.id}")
        print(f"Length   : {len(record.seq)} bp")
        print(f"Sequence : {record.seq}")
        print(f"Quality  : {record.letter_annotations['phred_quality']}")

    print("\nFASTQ file read successfully.")
    print("=" * 60)


if __name__ == "__main__":
    read_fastq()