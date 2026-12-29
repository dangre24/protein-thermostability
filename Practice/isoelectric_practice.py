from Bio.SeqUtils.ProtParam import ProteinAnalysis

sequence = "ACDEFGHIKLMNPQRSTVWY"
protein = ProteinAnalysis(sequence)
isoelectric_point = protein.isoelectric_point()
print ("Isoelectric Point:", isoelectric_point)

seq_a = "DDDDDEEEEE"
seq_b = "KKKKKRRRRR"
protein_a = ProteinAnalysis(seq_a)
protein_b = ProteinAnalysis(seq_b)
pi_a = protein_a.isoelectric_point()
pi_b = protein_b.isoelectric_point()
print ("Isoelectric Point Protein a:", pi_a)
print ("Isoelectric Point Protein b:", pi_b)
