x = input("Введите список чисел через пробел: ")
y = list(map(int, x.split()))
absmin = min(abs(z) for z in y)
print(f"Наименьший модуль элемента: {absmin}")
zero = y.index(0)
index = 0
dig = 1
abssum = 0
while index < len(y):
    if y[index] == y[zero + dig]:
        abssum += abs(y[index])
        dig += 1
    index += 1
print(f"Сумма модулей после первого нуля: {abssum}")
ynew = y[0::2] + y[1::2]
print(f"Новая сортировка списка: {ynew}")