def calculate_structure_sum(*args):
    total_sum = 0
    for item in args:
        if isinstance(item, (int, float)):
            total_sum += item
        elif isinstance(item, str):
            total_sum += len(item)
        elif isinstance(item, dict):
            for key, value in item.items():
                total_sum += len(str(key)) + calculate_structure_sum(value) #  Учитываем длину ключа
        elif isinstance(item, (list, tuple, set)):
            total_sum += calculate_structure_sum(*item)  # Рекурсивный вызов для вложенных списков, кортежей и множеств
        elif item is None:
            pass # игнорируем None
        else:
            print(f"Warning: неопределенный тип данных: {type(item)}. ПРОПУЩЕНО.")

    return total_sum


data_structure = [
    [1, 2, 3],
    {'a': 4, 'b': 5},
    (6, {'cube': 7, 'drum': 8}),
    "Hello",
    ((), [{(2, 'Urban', ('Urban2', 35))}])
]

result = calculate_structure_sum(*data_structure)
print(result)  # Вывод: 99
#Ссылка на репозиторий: https://github.com/VitaliyMenyaylo/Urban-lesson/blob/main/modyle_3_7.py
