import sys

x = input("Введите список чисел через пробел: ")
y = tuple(map(int, x.split()))
index = 0
while index < len(y) - 1:
    if y[index] > y[index + 1]:
        print(f"{y.index(y[index + 1])}-й элемент меньше предыдущего")
        sys.exit(1)
    index += 1
print("Список упорядочен")