#С помощью функций получить вертикальную и горизонтальную линии. Линия
# проводится многократной печатью символа. Заключить слово в рамку из
# полученных линий.

def word_in_frame(word, char="*"):
    # Длина рамки: длина слова + по одному пробелу и символу с каждой стороны
    border_length = len(word) + 4
    top_bottom = char * border_length
    # Вывод рамки со словом
    print(top_bottom)
    print(f"{char} {word} {char}")
    print(top_bottom)


word_in_frame("Привет")
