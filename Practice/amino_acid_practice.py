sequence =  "AAAKKLLV"

protein_length = len(sequence)

alanine_count = sequence.count("A")
lysine_count = sequence.count("K")
leucine_count = sequence.count("L")
valine_count = sequence.count("V")


alanine_percentage = (alanine_count / protein_length) * 100
lysine_percentage = (lysine_count / protein_length) * 100
leucine_percentage = (leucine_count / protein_length) * 100
valine_percentage = (valine_count / protein_length) * 100


print ("Alanine Count:", alanine_count)
print ("Alanine Percentage:", alanine_percentage)

print ("Lysine Count:", lysine_count)
print ("Lysine Percentage:", lysine_percentage)

print ("Leucine Count:", leucine_count)
print ("Leucine Percentage:", leucine_percentage)

print ("Valine Count:", valine_count)
print ("Valine Percentage", valine_percentage)