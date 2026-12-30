# The Task:

# Анализ журнала событий MCU (6 баллов)
# Даны логи:
# logs = [    ("UART", "ERROR"),    ("SPI", "OK"),    ("UART", "ERROR"),    ("I2C", "WARNING"),    ("SPI", "ERROR"),    ("CAN", "OK"),    ("UART", "WARNING"),    ("I2C", "ERROR"),    ("SPI", "ERROR"),    ("UART", "ERROR"),    ("ADC", "OK")]


# Необходимо написать три отдельные функции.
# filter_events(logs, status="ERROR")

# Возвращает список кортежей с указанным статусом.

# count_events(events)

# Принимает отфильтрованные события и возвращает словарь количества событий по интерфейсам.

# analyze_logs(logs, critical_limit=2)

# Вызывает вспомогательные функции, определяет критические интерфейсы и формирует итоговый отчёт.


# Пример вызова:
# report = analyze_logs(logs)pprint(report, sort_dicts=False)


# Ожидаемый результат:
# {    "errors": {        "UART": 3,        "SPI": 2,        "I2C": 1    },    "warnings": {        "I2C": 1,        "UART": 1    },    "critical": {"UART", "SPI"},    "healthy": {"CAN", "ADC"},    "total_errors": 6,    "total_warnings": 2}


# Критическими считаются интерфейсы с количеством ошибок не меньше critical_limit. Здоровыми считаются интерфейсы, у которых нет ни ошибок, ни предупреждений.

# Обязательные требования:
# - Использовать все три функции.
# - Повторно использовать filter_events() и count_events() для обработки ошибок и предупреждений.
# - Использовать get() при подсчёте событий.
# - Использовать Set Comprehension и операции над множествами.
# - Не дублировать алгоритмы вспомогательных функций внутри analyze_logs().
# - Не изменять исходный список логов.
# - Возвращать отчёт через return.

from pprint import pprint
import json 

logs = [
    ("UART", "ERROR"),
    ("SPI", "OK"),
    ("UART", "ERROR"),
    ("I2C", "WARNING"),
    ("SPI", "ERROR"),
    ("CAN", "OK"),
    ("UART", "WARNING"),
    ("I2C", "ERROR"),
    ("SPI", "ERROR"),
    ("UART", "ERROR"),
    ("ADC", "OK")
]

def filter_events(logs, status="ERROR"):
    errors = [(k, e) for k, e in logs if e == status]
    return errors
errors = filter_events(logs)
warnings = filter_events(logs, "WARNING")
normal = filter_events(logs, "OK")

error_interfaces = {k for k, v in errors}
warning_interfaces = {k for k, v in warnings}
normal_interfaces = {k for k, v in normal}

def count_events(events):
    count = {}
    for interface, status in events:
        count[interface] = count.get(interface, 0) + 1
    return count

def analyze_logs(logs, critical_limit=2):
    report = {
    "errors": count_events(errors),
    "warnings": count_events(warnings),
    "critical": {k for k, v in count_events(errors).items() if v >= critical_limit},
    "healthy": normal_interfaces - warning_interfaces - error_interfaces,
    "total_errors": len(errors),
    "total_warnings": len(warnings)
    }
    return report 

pprint(analyze_logs(logs), width=80, sort_dicts=False, compact=True)