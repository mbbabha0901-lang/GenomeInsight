from Bio import SeqIO

file_path = "../data/sample.fasta"

motif = "ATG"

for record in SeqIO.parse(file_path, "fasta"):

    sequence = str(record.seq).upper()

    print("=" * 50)
    print("Sequence ID :", record.id)

    positions = []

    start = 0

    while True:
        pos = sequence.find(motif, start)

        if pos == -1:
            break

        positions.append(pos + 1)

        start = pos + 1

    if positions:
        print("Motif:", motif)
        print("Found at positions:", positions)
    else:
        print("Motif not found")