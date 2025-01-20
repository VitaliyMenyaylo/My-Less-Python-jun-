def get_multiplied_digits(number:int):
    str_number = str(number)
    if len(str_number) == 1:
        if int(str_number) == 0 : str_number = 1 #Для того чтобы не учитывался 0 на конце.
        return int(str_number)
    else:
        first = int(str_number[0])
        return first * get_multiplied_digits(int(str_number[1:]))

result = get_multiplied_digits(40203)
print(result)
result2 = get_multiplied_digits(402030)
print(result2)
result3 = get_multiplied_digits(1000123)
print(result3)
# Ссылка на репозиторий https://github.com/VitaliyMenyaylo/Urban-lesson/edit/main/module_3_6.py
