# Блок 1. Методы списка
# Туристы готовятся к походу. Им важно перераспределить нагрузку в рюкзаке правильно. Давай поможем им
# сделать рюкзак более комфортным во время похода.
from webbrowser import BackgroundBrowser

backpack = ['палатка', 'спальник', 'рюкзак', 'горелка', 'дождевик', 'фонарик', 'карта', 'компас', 'спички', 'горелка',
            'телевизор', 'фонарик']

print(1.1)
# Задание 1.1. Замени карту из списка на навигатор, отобрази содержимое рюкзака.

x = backpack.index("карта")
backpack.remove("карта")
backpack.insert(x, "навигатор")
print(backpack)

print(1.2)
# Задание 1.2. Положи в рюкзак верёвку, отобрази содержимое рюкзака.

backpack.append("верёвка")
print(backpack)

print(1.3)
# Задание 1.3. Поменяй вещи в рюкзаке в противоположном порядке двумя известными тебе способами, отобрази содержимое рюкзака.

backpack.reverse()
print(backpack)

backpack = backpack[::-1]
print(backpack)

print(1.4)
# # Задание 1.4. Убери телевизор из рюкзака, отобрази содержимое рюкзака.

backpack.remove("телевизор")
print(backpack)

print(1.5)
# Задание 1.5. Положи в рюкзак посередине бутылку для набора воды, отобрази содержимое рюкзака.

x = len(backpack) // 2
backpack.insert(x, "бутылка")
print(backpack)

print(1.6)
# Задание 1.6. Подсчитай, сколько фонариков и горелок у нас, и выведи их количество на экран с пояснением.

x = backpack.count("фонарик")
y = backpack.count("горелка")
print(f"В рюкзаке {x} фонарика и {y} горелки")

print(1.7)
# Задание 1.7. Подсчитай количество вещей в рюкзаке и выведи его на экран.

print(len(backpack))

print(1.8)
# Задание 1.8. В рюкзаке слишком много вещей, его не получается застегнуть. Нужно удалить последний элемент
# из рюкзака и вывести содержимое рюкзака на экран.

backpack.pop()
print(backpack)

print(1.9)
# Задание 1.9. В туристическую группу хочет присоединиться ещё один человек, но у него нет никакого снаряжения.
# Нужно создать для него копию рюкзака и отобразить его содержимое. В копию добавь любой предмет и отобрази на экране
# 2 рюкзака: скопированный и изначальный. Затем удали добавленный предмет.

backpack_b = backpack.copy()
print(backpack_b)
backpack_b.append("шокер")
print(backpack_b, backpack)
backpack_b.pop()

print("1.10")
# Задание 1.10. Удали дубликаты из рюкзака, переместив их в другой рюкзак. Отобрази оба списка на экране.

backpack_c = []
backpack_copy = backpack.copy()
while backpack_copy:
    item = backpack_copy.pop()  # без ии не додумался, POP не просто удаляет, а забирает в память
    count = backpack.count(item)
    if count > 1:
        backpack_c.append(item)
    while backpack.count(item) > 1:
        backpack.remove(item)

print(backpack)
print(backpack_c)

print(1.11)
# Задание 1.11 Отсортируй содержимое первого рюкзака в обратном порядке, затем найди первые 5 предметов (с помощью среза)
# и переложи во второй рюкзак. Отобрази содержимое обоих рюкзаков на экране.

backpack = backpack[::-1]
first5 = backpack[0:5]
while first5:
    item = first5.pop()
    backpack_b.append(item)
    backpack.remove(item)
print(backpack)
print(backpack_b)

# Блок 2. List comprehensions
# Давай посмотрим, что есть в рюкзаке.

backpack = ['фонарик', 'горелка', 'фонарик', 'спички', 'спальник', 'рюкзак', 'навигатор']

print(2.1)
# Задание 2.1. Создай список, содержащий длины названий предметов из рюкзака, и отобрази его на экране.

SpisokDlin = []
x = backpack[:]
x.reverse()
while x:
    item = x.pop()
    SpisokDlin.append(len(item))
print(SpisokDlin)

print(2.2)
# Задание 2.2. Создай список вещей рюкзака, длина слов которых является чётной, и отобрази его на экране.

SpisokChetnVeshei = []
x = backpack[:]
while x:
    item = x.pop()
    if len(item) % 2 == 0:
        SpisokChetnVeshei.append(item)
print(SpisokChetnVeshei)

print(2.3)
# Задание 2.3. Используя range(), создай список из строк в формате "индекс: слово" (где слово — это предмет из рюкзака)
# и отобрази его на экране.

for i in range(len(backpack)):  # без ии не додумался бы, что в range можно запихнуть длину
    x = (f"{i}: {backpack[i]}")
    print(x)

print(2.4)
# Задание 2.4. Разверни каждое слово в рюкзаке, отобрази содержимое рюкзака.

for i in range(len(backpack)):
    backpack[i] = backpack[i][::-1]
print(backpack)

print(2.5)
# Задание 2.5. Создай список первых букв каждого слова, отобрази его на экране.

backpack = ['фонарик', 'горелка', 'фонарик', 'спички', 'спальник', 'рюкзак', 'навигатор']
SpisokPervBukv = []
x = backpack[:]
for i in range(len(backpack)):
    x[i] = x[i][0:1:]
    SpisokPervBukv.append(x[i])
print(SpisokPervBukv)