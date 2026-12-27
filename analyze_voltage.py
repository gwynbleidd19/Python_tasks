
# The Task:

#  Дан список напряжений:
# voltages = [3.3, 2.8, 3.1, 2.5, 3.2]


# Самостоятельно напиши функцию analyze_voltages, которая:
# - Принимает список напряжений и пороговое значение threshold, по умолчанию равное 3.0.
# - Создаёт список напряжений ниже порога.
# - Вычисляет среднее напряжение всех измерений с округлением до двух знаков.
# - Возвращает оба результата в виде кортежа.
# Используй аннотации типов и List Comprehension. Список на входе считай непустым.

voltages = [3.3, 2.8, 3.1, 2.5, 3.2]
threshold = 3.0

def analyze_voltages(voltages, threshold) -> float:
    sort = [i for i in voltages if i < threshold]
    avg = sum(voltages) / len(voltages)

    return sort, avg

print(analyze_voltages(voltages, threshold))