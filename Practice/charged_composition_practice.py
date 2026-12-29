from Bio.SeqUtils.ProtParam import ProteinAnalysis

sequence = "ACDEFGHIKLMNPQRSTVWY"
protein = ProteinAnalysis(sequence)
counts = protein.count_amino_acids()
length = len(sequence)

basic_per = ((counts["K"] + counts["R"] + counts["H"]) / length) * 100
acidic_per = ((counts["D"]+ counts["E"]) / length) * 100
charged_per = basic_per + acidic_per
charge_difference = basic_per - acidic_per

print ("Basic Residue Percentage:", basic_per)
print ("Acidic Residue Percentage:", acidic_per)
print ("Total Charged Composition:", charged_per)
print ("Charged Composition Difference:", charge_difference)