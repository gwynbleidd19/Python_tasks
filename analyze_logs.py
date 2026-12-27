# The Task:

# 8. Функция анализа логов MCU (2 балла)
# logs = [("UART", "ERROR"), ("SPI", "OK"), ("UART", "ERROR"), ("I2C", "ERROR"), ("CAN", "OK"), ("SPI", "ERROR")]


# Напиши функцию analyze_logs(logs), которая возвращает словарь следующего вида:
# {"error_count": {"UART": 2, "I2C": 1, "SPI": 1}, "critical": {"UART"},"healthy": {"CAN"}}


# Критическими считаются интерфейсы с двумя и более ошибками.

# Требования: используй return, распаковку кортежей, get(), 
# Set Comprehension и операции над множествами. 
# Функция не должна выводить информацию в консоль — вывод организуй отдельно после её вызова.

logs = [
    ("UART", "ERROR"),
    ("SPI", "OK"),
    ("UART", "ERROR"),
    ("I2C", "ERROR"),
    ("CAN", "OK"),
    ("SPI", "ERROR")
]

from pprint import pprint

def analyze_logs(logs):
    
    error_count = {}
    
    for interface, status in logs:
        if status == "ERROR":
            error_count[interface] = error_count.get(interface, 0) + 1 

    critical = {i for i, j in error_count.items() if j >= 2}

    yes_healthy = {i for i, j in logs if j == "OK"}
    no_healthy = {i for i, j in logs if j == "ERROR"}
    healthy = yes_healthy - no_healthy

    return {
        "error_count": error_count,
        "critical": critical,
        "healthy": healthy
    }

pprint(analyze_logs(logs), sort_dicts=False)

    

  
