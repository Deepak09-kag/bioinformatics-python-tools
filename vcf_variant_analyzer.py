count = 0

with open("variants.vcf") as f:
    for line in f:
        if not line.startswith("#"):
            count += 1

print("Total variants:", count)