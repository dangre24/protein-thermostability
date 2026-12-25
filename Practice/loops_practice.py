sequence = "AAAKKLLV"
amino_acids = "ACDEFGHIKLMNPQRSTVWY"
length_amino = len(amino_acids)
length_seq = len(sequence)

for amino_acid in amino_acids:
    count = sequence.count(amino_acid)
    amino_acid_percentage = (count / length_seq) * 100
    print (amino_acid, count, amino_acid_percentage)