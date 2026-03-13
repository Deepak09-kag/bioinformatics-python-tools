sequence = "ATATATATATA"
motif = "TATA"

for i in range(len(sequence)-len(motif)+1):
    if sequence[i:i+len(motif)] == motif:
        print("Motif found at position", i)