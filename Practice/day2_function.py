def calculate_composition(sequence):
    amino_acids = "ACDEFGHIKLMNPQRSTVWY"
    length = len(sequence)
    composition = {}
    for amino_acid in amino_acids:
        count = sequence.count(amino_acid)
        amino_acid_per = (count / length) * 100
        composition [amino_acid] = amino_acid_per
    return composition


result = calculate_composition("MKTLLVAGAVILGATK")
print (result)
    




