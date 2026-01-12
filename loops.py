# Блок 1. Операторы break, continue
# Задание 1.1. Дано предложение: "Python is the best programming language". Выведи все слова, которые
# длиннее трёх букв.

x = "Python is the best programming language"
x = x.split()
for item in x:
    if len(item) > 3:
        print(item)

# Задание 1.2. Используя break, найди первое число от 15 до 100, которое делится на 13 без остатка.

for x in range(15, 101):
    if x % 13 == 0:
        print(x)
        break

# Задание 1.3. Выведи все числа от 1 до 30, кроме тех, которые делятся на 5.

for x in range(1, 31):
    if x % 5 != 0:
        print(x)

# Задание 1.4. Используя вложенные циклы, найди первую пару чисел (x, y),
# сумма которых равна 50, где x и y берутся из диапазона 1-100.

for x in range(1, 101):
    for y in range(x + 1, 101):
        if x + y == 50:
            print(x, y)
            break
        else:
            continue
    break

# Задание 1.5. Выведи все возможные пары координат (x, y) в виде матрицы, где x и y меняются от 1 до 3.

for x in range(1, 4):
    for y in range(1, 4):
        print((x, y), end='')
    print()

print()
# Блок 2. Итерация по строкам
# Туристы готовятся к походу. Им важно иметь список вещей, который будет понятен всем участникам похода.


# Задание 2.1. Выведи все элементы списка с новой строки с помощью цикла for (предварительно из строки
# # создав список). В дальнейших задачах ты будешь работать именно с созданным списком.
backpack = "вереВКа, спИЧки, коМПАс, нАВигатор, фОНарик, гореЛКа, рюкзАК, спалЬник, палаткА"
backpack = backpack.split(", ")
for item in backpack:
    print(item)

print()
# Задание 2.2. Выведи все слова в правильном регистре с помощью цикла for (первая буква заглавная,
# остальные строчные).

for item in backpack:
    print(item.title())

print()
# Задание 2.3. Переверни каждое слово в списке (с помощью цикла while).

index = 0
while index < len(backpack):
    backpack[index] = (backpack[index][::-1])
    index += 1
print(backpack)

print()
# Задание 2.4. Выведи только слова, начинающиеся на гласную букву (с помощью цикла for).

vowels = "АаЕеЁёЫыОоЭэЯяИиУуЮю"
for item in backpack:
    if item[0] in vowels:
        print(item)

print(25)
# Задание 2.5. Выведи все слова в нижнем регистре (с помощью цикла while).

index = 0
while index < len(backpack):
    backpack[index] = backpack[index].lower()
    index += 1
print(backpack)

print()
# Задание 2.6. Найди самое длинное слово (с помощью цикла for).

longest_word = backpack[0]
for item in backpack:
    if len(item) > len(longest_word):
        longest_word = item
print(longest_word)

print()
# Задание 2.7. Удали из списка слова, в которых больше 7 букв (с помощью цикла while).

index = 0
while index < len(backpack):
    if len(backpack[index]) > 7:
        backpack.remove(backpack[index])
    index += 1
print(backpack)

print()
# Задание 2.8. К каждому предмету добавь восклицательный знак (с помощью цикла while).

index = 0
while index < len(backpack):
    backpack[index] = backpack[index] + "!"
    index += 1
print(backpack)