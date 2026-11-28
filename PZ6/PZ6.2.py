#Дан список A размера N и целые числа K и L (1 < K < L < N).
# Переставить в обратном порядке элементы списка, расположенные между элементами (Ak) и (Al),
# включая эти элементы.

import random
print(" Подсказка: (1 < K < L < N)")
N = int(input("Введите размер списка N: "))

A = []
for i in range(N):
    A.append(random.randint(1, 200))
print(A)
K = int(input("Введите K: "))
L = int(input("Введите L: "))
if 1 < K < L < N:
    part = A[K - 1 : L]
    part.reverse()

    A[K - 1 : L] = part
    print("Результат:", A)
else:
    print("Должно быть так: 1 < K < L < N")
