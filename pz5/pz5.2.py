#Описать функцию DigitCountSum(K, C, S), находящую количество C цифр целого
#положительного числа K, а также их сумму S (K — входной, C и S — выходные
#параметры целого типа). С помощью этой функции найти количество и сумму цифр
#для каждого из пяти данных целых чисел.
K = input("Введите целое положительно число: ")
while True:
    try:
        K = int(K)
        break
    except ValueError:
        print("Ошибка")
        K = input("Введите целое положительно число: ")
def DigitCountSum(K):
    K = int(K)
    a = K
    C = 0
    while a != 0:
        C += 1
        a //= 10
    S = 0
    while K != 0:
        b = K%10
        S += b
        K //=10
    return C, S
C, S = DigitCountSum(K)
print(C, S)

d = 4
while d !=0:
    K = int(input("Введите целое положительно число: "))
    d -= 1
    C, S = DigitCountSum(K)
    print(C, S)
