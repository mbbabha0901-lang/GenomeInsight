from Bio import SeqIO

def load_sequence(file_path="../data/sample.fasta"):
    """
    Load the first sequence from a FASTA file.
    """
    return next(SeqIO.parse(file_path, "fasta"))