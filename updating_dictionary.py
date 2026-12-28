
# The Task: 

# Безопасное изменение конфигурации (2 балла)
# config = {    "baudrate": 9600,    "timeout": 100,    "enabled": True}


# Напиши функцию update_config(config, **kwargs), которая обновляет переданные параметры, но не изменяет исходный словарь.

# Пример вызова:
# new_config = update_config(    config,    baudrate=115200,    timeout=500)print(config)print(new_config)


# Ожидаемый вывод:
# {'baudrate': 9600, 'timeout': 100, 'enabled': True}{'baudrate': 115200, 'timeout': 500, 'enabled': True}


# Считай, что словарь не содержит вложенных изменяемых объектов. Новые ключи добавлять разрешено.

config = {
    "baudrate": 9600,
    "timeout": 100,
    "enabled": True
}

def update_config(config, **kwargs):
    copy_config = config.copy()
    copy_config.update(kwargs)
    return copy_config 

new_config = update_config(
    config,
    baudrate=115200,
    timeout=500
)

print(config)
print(new_config)