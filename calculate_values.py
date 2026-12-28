
# The Task 

# Напиши функцию calculate_stats, принимающую произвольное количество числовых позиционных аргументов.

# Вызов:
# calculate_stats(100, 200, 300, 400, 500)


# Функция должна возвращать словарь:
# {    "min": 100,    "max": 500,    "avg": 300.0,    "count": 5}


# Если аргументы отсутствуют, функция должна возвращать пустой словарь.

# Используй *args и return.

from pprint import pprint
import json

def calculate_stats(*values):
    if values == ():
        return {}
    stats = {
        "min": min(values),
        "max": max(values),
        "avg": sum(values) / len(values),
        "count": len(values)   
    }
    return stats

pprint(calculate_stats(100, 200, 300, 400, 500), width=1, sort_dicts=False)

pprint(calculate_stats(), width=1, sort_dicts=False)





