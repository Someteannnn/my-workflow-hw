from pathlib import Path

inp = Path("results/numbers.txt")
out = Path("results/result.txt")

total = 0
with inp.open() as f:
    for line in f:
        total += int(line.strip())

with out.open("w") as f:
    f.write(f"Sum = {total}\n")
