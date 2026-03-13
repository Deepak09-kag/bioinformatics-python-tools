count = 0

with open("sample.fastq") as f:
    for i, line in enumerate(f):
        if i % 4 == 0:
            count += 1

print("Total reads:", count)