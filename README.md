<<<<<<< HEAD
# my-workflow-hw
=======
# Snakemake workflow homework

## Описание
Пайплайн состоит из двух шагов:
1. Генерация чисел от 1 до 5
2. Подсчёт их суммы

## Требования
- Python 3
- Snakemake

## Установка
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск
Из корня репозитория:
```bash
snakemake --cores 1
```
Результаты появятся в `results/numbers.txt` и `results/result.txt`. Ожидаемое содержимое `results/result.txt`:
```
Sum = 15
```

>>>>>>> 16b4ee4 (Add workflow)
