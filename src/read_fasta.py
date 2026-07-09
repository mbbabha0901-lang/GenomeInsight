from utils import load_sequence

def read_fasta():

    record = load_sequence()

    print(record.id)
    print(record.description)

if __name__ == "__main__":
    read_fasta()