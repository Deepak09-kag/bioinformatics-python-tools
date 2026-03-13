seq = "ATGC"

comp = {"A":"T","T":"A","G":"C","C":"G"}

rev_comp = "".join(comp[b] for b in seq[::-1])

print("Sequence:", seq)
print("Reverse Complement:", rev_comp)