def calc_amino_acid_per(sequence, amino_acid):
    length = len(sequence)
    count = sequence.count(amino_acid)
    per = (count / length) * 100
    return per
a = calc_amino_acid_per ("AAAKKKLLVVVGG", "K")
b = calc_amino_acid_per ("AAAKKKLLVVVGG", "L")
c = calc_amino_acid_per ("AAAKKKLLVVVGG", "M")

print (a)
print (b)
print (c)