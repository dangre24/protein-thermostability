
def calculate_length(sequence):
    length = len(sequence)
    return length
result = calculate_length("MKTLLVAGAVILGATK")

def calculate_composition (sequence):
    amino_acids = "ACDEFGHIKLMNPQRSTVWY"
    length_seq = len(sequence)
    composition = {}

    for amino_acid in amino_acids:
        count = sequence.count(amino_acid)
        percentage = (count / length_seq) * 100
        composition[amino_acid] = percentage
    return composition

result = calculate_composition("AAAKKLLV")
print(result)

result = calculate_composition("AAAAA")
print(result)

result = calculate_composition("ACDEFGHIKLMNPQRSTVWY")
print(result)