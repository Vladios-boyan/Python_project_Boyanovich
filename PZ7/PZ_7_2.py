#Дана строка-предложение на русском языке и число K (0 < K < 10).
#Зашифровать строку, циклически заменив каждую букву на букву того же
#регистра, расположенную в алфавите на K-й позиции после исходной буквы.
#Букву «ё» в алфавите не учитывать, знаки препинания и пробелы не изменять.

text = input("Введите предложение на русском языке: ")
k = int(input("Введите K (от 1 до 9): "))

if 0 < k < 10:
    encrypted_text = ""

    for character in text:
        lower_character = character.lower()

        if "а" <= lower_character <= "е":
            index = ord(lower_character) - ord("а")
        elif "ж" <= lower_character <= "я":
            index = ord(lower_character) - ord("а") - 1
        else:
            encrypted_text += character
            continue

        index = (index + k) % 32
        if index < 6:
            encrypted_character = chr(ord("а") + index)
        else:
            encrypted_character = chr(ord("а") + index + 1)

        if character.isupper():
            encrypted_character = encrypted_character.upper()

        encrypted_text += encrypted_character

    print("Зашифрованная строка:", encrypted_text)
else:
    print("K должно быть больше 0 и меньше 10.")
