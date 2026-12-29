from Bio.SeqUtils.ProtParam import ProteinAnalysis
sequence = "ACDEFGHIKLMNPQRSTVWY"
protein = ProteinAnalysis(sequence)
instability_index = protein.instability_index()
print ("Instability Index:", instability_index)

seq_a = "AAAAAKKKKK"
seq_b = "AKAKAKAKAK"

protein_a = ProteinAnalysis(seq_a)
protein_b = ProteinAnalysis(seq_b)

ii_a = protein_a.instability_index()
ii_b = protein_b.instability_index()

print ("Instability Index Protein a:", ii_a)
print ("Instability Index Protein b:", ii_b)

seq_c = "AAAAADDDDD"
seq_d = "ADADADADAD"
protein_c = ProteinAnalysis(seq_c)
protein_d = ProteinAnalysis(seq_d)

ii_c = protein_c.instability_index()
ii_d = protein_d.instability_index()

print ("Instability Index Protein c:", ii_c)
print ("Instability Index Protein d:", ii_d)