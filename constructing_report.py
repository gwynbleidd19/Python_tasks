
# The Task 

# Декомпозиция инженерной утилиты (2 балла)
# Это наиболее важное задание с точки зрения Firmware Engineering.

# Даны измерения:
# measurements = [    ("PA0", 3.3),    ("PA1", 2.7),    ("PA0", 3.1),    ("PA2", 2.5),    ("PA1", 2.8),    ("PA2", 3.2)]


# Необходимо разделить программу на три функции:
# Функция	Назначение
# filter_low_voltage	Возвращает список кортежей с напряжением ниже порога
# count_violations	Подсчитывает количество нарушений по каждому выводу
# analyze_measurements	Вызывает первые две функции и формирует итоговый отчёт

from pprint import pprint
import json

measurements = [
    ("PA0", 3.3),
    ("PA1", 2.7),
    ("PA0", 3.1),
    ("PA2", 2.5),
    ("PA1", 2.8),
    ("PA2", 3.2)
]
threshold = 3.0

def filter_low_voltage(measurements, threshold: float=3.0):
    violations = [(k, v) for k, v in measurements if v < threshold]
    return violations

def count_violations(violations):
    count = {}
    for k, v in violations:
        count[k] = count.get(k, 0) + 1
    return count

def analyze_measurements(measurements, threshold: float=3.0):
    violations = filter_low_voltage(measurements, threshold)
    count = count_violations(violations)
    report = {
        "violations": violations,
        "count": count,
        "total": sum(count.values())
    }
    return report 


report = analyze_measurements(measurements, threshold)
pprint(report, width=60, indent=4, sort_dicts=False)