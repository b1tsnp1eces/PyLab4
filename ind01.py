x = input("Введите список чисел через пробел: ")
y = list(map(int, x.split()))
print(y)
count = 0 
index = 0
while index < len(y):
    if y[index] % 3 == 0:
        count += 1
    index += 1
print(f"Количество элементов кратных 3: {count}")
index2 = 0
mul = 1
while index2 < len(y):
    if y[index2] % 3 == 0:
        mul *= y[index2]
    index2 += 1
print(f"Произведение элементов кратных 3: {mul}")