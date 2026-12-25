sequence = "AAAKKKLLVVVGG"
length = len(sequence)
count_lysine = sequence.count("K")
lysine_per = (count_lysine / length) * 100
amino_acids = "ACDEFGHIKLMNPQRSTVWY"
composition = {}
len_compo = len(composition)

for amino_acid in amino_acids:
    count = sequence.count(amino_acid)
    percentage = (count / length) * 100
    composition [amino_acid] = percentage
    len_compo = len(composition)

print (composition)
print ("# of Composition Entries:", len(composition))
print ("Lysine Percentage:", composition["K"])

