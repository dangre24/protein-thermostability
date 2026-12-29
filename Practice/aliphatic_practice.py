from Bio.SeqUtils.ProtParam import ProteinAnalysis
sequence = "AAAAVIIILL"
protein = ProteinAnalysis(sequence)
counts = protein.count_amino_acids()
length = len(sequence)

a_per = (counts["A"] / length ) * 100
v_per = (counts["V"] / length) * 100
i_per = (counts["I"] / length) * 100
l_per = (counts["L"] / length) * 100

AI = a_per + (2.9 * v_per) + (3.9 * (i_per + l_per))
print ("Alphiatic Index:", AI)