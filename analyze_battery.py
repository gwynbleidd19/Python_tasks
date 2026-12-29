# The Task

# Задание 11. Анализ состояния аккумулятора (4 балла)
# Даны измерения напряжения:
# voltages = [3.7, 3.1, 3.9, 2.8, 4.1, 3.0]


# Напиши функцию analyze_battery, которая принимает список напряжений и два необязательных параметра:

# min_voltage = 3.2

# max_voltage = 4.2

# Функция должна возвращать словарь:
# {    "average": 3.43,    "low": [3.1, 2.8, 3.0],    "high": [],    "normal_count": 3}


# Требования:
# - Среднее напряжение округляется до двух знаков.
# - low содержит значения строго ниже минимального порога.
# - high содержит значения строго выше максимального порога.
# - normal_count — количество измерений в допустимом диапазоне, включая границы.
# - Используй List Comprehension и полные аннотации типов.
# - При пустом списке функция возвращает пустой словарь.

from pprint import pprint
import json

voltages = [3.7, 3.1, 3.9, 2.8, 4.1, 3.0]

def analyze_battery(voltages, min_voltage=3.2, max_voltage=4.2):
    low = [value for value in voltages if value < min_voltage]
    high = [value for value in voltages if value > max_voltage]
    report = {
        "average": round(sum(voltages) / len(voltages), 2),
        "low": low,
        "high": high,
        "normal_count": len(voltages) - len(low) - len(high)
    }
    return report

pprint(analyze_battery(voltages), width=60, sort_dicts=False)