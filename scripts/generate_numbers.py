from pathlib import Path

out = Path("results/numbers.txt")
out.parent.mkdir(parents=True, exist_ok=True)

with out.open("w") as f:
    for i in range(1, 6):
        f.write(f"{i}\n")
