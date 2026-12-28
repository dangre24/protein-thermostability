from Bio.SeqUtils.ProtParam import ProteinAnalysis

sequence = "ACDEFGHIKLMNPQRSTVWY"
protein = ProteinAnalysis(sequence)
print (protein)
print (type(protein))

molecular_weight = protein.molecular_weight()
print ("Molecular Weight (Da):", molecular_weight)

print ("Sequence Length:", len(sequence))
mw_kiloda = molecular_weight / 1000
print ("Molecular Weight (Kilo Da):", mw_kiloda)

amino_acids_counts = protein.count_amino_acids()
print ("Amino Acid Counts:", amino_acids_counts)

lysine_residues = amino_acids_counts["K"]
lysine_per = (lysine_residues / len(sequence)) * 100
num_amino_acids = sum(amino_acids_counts.values())

print ("Lysine Residues:", lysine_residues)
print ("Lysine Percentage:", lysine_per)
print ("Total Amino Acids:", num_amino_acids)

amino_acids_comp = {}
for amino_acid, count in amino_acids_counts.items():
    percentage = (count / len(sequence) * 100)
    amino_acids_comp[amino_acid] = percentage
print ("Amino Acid Composition:", amino_acids_comp)

print ("Tryptophan %:", amino_acids_comp["W"])
print ("Total Composition %:", sum(amino_acids_comp.values()))

hydrophobicity  = protein.gravy()
print ("Hydrophobicity (GRAVY):", hydrophobicity)

seq_a = "IIIIIVVVVV"
seq_b = "KKKKKRRRRR"

protein_a = ProteinAnalysis(seq_a)
gravy_a = protein_a.gravy()
print ("Sequence A GRAVY:", gravy_a)

protein_b = ProteinAnalysis(seq_b)
gravy_b = protein_b.gravy()
print ("Sequence B GRAVY:", gravy_b)

print ("Aromaticity:", protein.aromaticity())
print ("Aromaticity %:", protein.aromaticity() * 100)