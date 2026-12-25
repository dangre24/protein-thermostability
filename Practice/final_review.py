def calc_comp(sequence):
    acids = "ACDEFGHIKLMNPQRSTVWY"
    composition = {}
    length = len(sequence)
    for amino_acid in acids:
        count = sequence.count(amino_acid)
        percent = (count / length) * 100
        composition [amino_acid] = percent
    return composition

a = calc_comp("MMMAAKKLLV")
print (a)

