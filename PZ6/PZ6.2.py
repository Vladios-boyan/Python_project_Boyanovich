#Дан список A размера N и целые числа K и L (1 < K < L < N).
# Переставить в обратном порядке элементы списка, расположенные между элементами (Ak) и (Al),
# включая эти элементы.
N = int(input("Введите размер списка N: "))

A = []
for i in range(N):
    element = int(input(f"Введите элемент №{i + 1}: "))
    A.append(element)

K = int(input("Введите K: "))
L = int(input("Введите L: "))

part = A[K - 1 : L]
part.reverse()

A[K - 1 : L] = part
print("Результат:", A)
