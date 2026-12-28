
# The Task 

# Даны измерения:
# adc = {    "PA0": 1024,    "PA1": 2048,    "PA2": 4095}


# Напиши функцию convert_adc, которая:
# - Принимает словарь измерений.
# - Принимает vref со значением по умолчанию 3.3.
# - Принимает resolution со значением по умолчанию 12.
# - Возвращает новый словарь напряжений с округлением до двух знаков.
# - Использует Dictionary Comprehension и полные аннотации типов.
# Формула:
# \[
# U=\frac{ADC}{2^{resolution}-1}\cdot V_{ref}
# \]

# Ожидаемый результат:
# {'PA0': 0.83, 'PA1': 1.65, 'PA2': 3.3}

adc = {
    "PA0": 1024,
    "PA1": 2048,
    "PA2": 4095
}

def convert_adc(adc: dict, vref: float=3.3, resolution: int = 12) -> dict:
    voltages = {k: round(v / (2 ** resolution - 1) * vref, 2) for k, v in adc.items()}
    return voltages

print(convert_adc(adc))
