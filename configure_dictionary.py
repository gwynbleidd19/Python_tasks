
# The Task

# Напиши функцию configure_uart, принимающую произвольные именованные аргументы.

# Конфигурация по умолчанию:
# {    "port": "COM1",    "baudrate": 9600,    "timeout": 100,    "parity": "NONE"}


# Пример вызова:
# config = configure_uart(    port="COM5",    baudrate=115200)


# Ожидаемый результат:
# {    "port": "COM5",    "baudrate": 115200,    "timeout": 100,    "parity": "NONE"}


# Неизвестные параметры должны игнорироваться. Используй **kwargs и возвращай готовый словарь.


def configure_uart(**new_config):
    config = {
    "port": "COM1",
    "baudrate": 9600,
    "timeout": 100,
    "parity": "NONE"
}
    config.update({k: v for k, v in new_config.items() if k in config})
    return config

print(configure_uart(
    port="COM5",
    baudrate=115200,
    enabled=True # example of non-approaching key 
))





