sequence = "AAAKKLLV"
amino_acids = "ACDEFGHIKLMNPQRSTVWY"

length_seq = len(sequence)
composition = {}

for amino_acid in amino_acids:
    count = sequence.count(amino_acid)
    percentage = (count / length_seq) * 100

    composition [amino_acid] = percentage

print ("Percentage of Lysine:", composition ["K"])
print ("Percentage of Valine:", composition ["V"])
print(len(composition))
