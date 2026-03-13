def gc_content(seq):
    g = seq.count("G")
    c = seq.count("C")
    return (g + c) / len(seq) * 100

sequence = "ATGCGCGTA"

print("Sequence:", sequence)
print("Length:", len(sequence))
print("GC Content:", gc_content(sequence))