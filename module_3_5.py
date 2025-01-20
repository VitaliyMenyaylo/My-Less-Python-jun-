def single_root_words (root_word, *other_words):
    same_words=[]
    for param in other_words:
        if (root_word.lower() in param.lower()) or (param.lower() in root_word.lower()):
            same_words.append(param)
    return same_words

result1 = single_root_words('rich', 'richiest', 'orichalcum', 'cheers', 'richies')
result2 = single_root_words('Disablement', 'Able', 'Mable', 'Disable', 'Bagel')

print(result1)
print(result2)
# Ммылка на репозиторий: https://github.com/VitaliyMenyaylo/Urban-lesson/blob/main/module_3_5.py
