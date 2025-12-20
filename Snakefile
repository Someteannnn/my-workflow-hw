rule all:
    input:
        "results/result.txt"

rule generate_numbers:
    output:
        "results/numbers.txt"
    shell:
        "python3 scripts/generate_numbers.py"

rule sum_numbers:
    input:
        "results/numbers.txt"
    output:
        "results/result.txt"
    shell:
        "python3 scripts/sum_numbers.py"
