# Блок 1. Работа с кортежами: итерация и срезы
# Турагентство готовит большой тур по Европе со списком городов и достопримечательностей.
# Помоги турагентам собрать статистику по подготовленному путешествию.

cities = ("Париж", "Рим", "Берлин", "Лондон", "Москва")
landmarks = ("Лувр", "Колизей", "Бундестаг", "Биг Бен", "Кремль")

# Задание 1.1. Выведи список городов с порядковыми номерами с помощью enumerate().
print(1.1)

for i, city in enumerate(cities):
    print(f"{i + 1}. {city}")

# Задание 1.2. Сделай то же самое, что и в задании 1.1, но без enumerate().
print(1.2)

SpisokGorodov = [f"{i + 1}. {cities[i]}" for i in range(len(cities))]
print('\n'.join(SpisokGorodov))

# Задание 1.3. Выведи города в обратном порядке.
print(1.3)

print(cities[::-1])

# Задание 1.4. Выведи только те города, которые находятся между первым и последним.
print(1.4)

print(cities[1:-1])

# Задание 1.5. Выведи каждый второй город.
print(1.5)

print(cities[1::2])

# Задание 1.6. Выведи все достопримечательности, начинающиеся на букву Б.
print(1.6)

NaB = [item for item in landmarks if item[0] == "Б"]
print(NaB)

# Задание 1.7. Выведи срез из трёх городов, начиная с города "Берлин".
print(1.7)

x = cities.index("Берлин")
print(cities[x:x + 3])

# Задание 1.8. Создай кортеж, в котором каждый город маршрута повторяется дважды подряд.
print(1.8)

Po2Goroda = tuple(city for city in cities for i in range(2))
print(Po2Goroda)

# Задание 1.9. Выведи только первые три города с восклицательным знаком.
print(1.9)

TriGoroda = [city + "!" for city in cities[:3]]
print(TriGoroda)

# Задание 1.10. Измени кортеж cities, добавив ещё два города, и при этом выведи id кортежа
# до и после изменений.
print("1.10")

print("До", id(cities))
cities = cities + ("Ванкувер", "Токио")
print("После", id(cities))
print(cities)

# Блок 2. Методы кортежей

visited = ("Рим", "Париж", "Рим", "Вена", "Париж", "Рим")
countries = ("Франция", "Италия", "Франция", "Австрия", "Германия", "Германия")
eurotrip = ("Минск", "Варшава", "Будапешт", ["Загреб", "Зальцбург", "Вена"], "Мюнхен")

# Кортеж eurotrip используется только в задаче 2.11, в остальных задачах речь идёт о городах из кортежа visited.
# Задание 2.1. Используя цикл, выведи, сколько раз турист был в каждом городе в следующем виде:
# {city}: {amount} раз(а)
# {city}: {amount} раз(а)
print(2.1)

visitedSet = set(visited)
for city in visitedSet:
    print(f"{city}: {visited.count(city)} раз(а)")

# Задание 2.2. Найди индекс первого вхождения Вены в кортеже посещённых городов visited.
print(2.2)

print(visited.index("Вена"))

# Задание 2.3. Проверь, был ли турист в Амстердаме, если нет — выведи сообщение.
print(2.3)

if "Амстердам" in visited:
    print("Был")
else:
    print("Не был")

# Задание 2.4. Выведи город, который был посещён чаще других.
print(2.4)

k = 0
city = 0
for item in set(visited):
    if visited.count(item) > k:
        k = visited.count(item)
        city = item
print(city)

# Задание 2.5. Выведи все города, которые встречаются только один раз.
print(2.5)

for city in set(visited):
    if visited.count(city) == 1:
        print(city)

# Задание 2.6. Выведи количество уникальных стран.
print(2.6)

print(len(set(countries)))

# Задание 2.7. Выведи индексы всех посещений Парижа.
print(2.7)

x = 0
for item in visited:
    if item == "Париж":
        print(visited.index(item, x))
        x = 1 + visited.index(item)

# Задание 2.8. Выведи, у какого города больше всего посещений — у Рима или Вены?
print(2.8)

if visited.count("Рим") > visited.count("Вена"):
    print("Рим")
else:
    print("Вена")

# Задание 2.9. Если город встречается два раза или более — выведи город и его количество.
print(2.9)

for item in set(visited):
    if visited.count(item) >= 2:
        print(item, visited.count(item))

# Задание 2.10. Найди индекс первого вхождения города Вена в диапазоне 2-4.
print("2.10")

print(visited.index("Вена", 2, 4))

# Задание 2.11. Выведи кортеж eurotrip и его id на экран. Затем добавь в список внутри кортежа город
# "Любляна" и удали "Зальцбург". После выведи кортеж и его id снова.
print("2.11")

print(eurotrip)
print(id(eurotrip))
eurotrip[3].append("Любляна")
eurotrip[3].remove("Зальцбург")
print(eurotrip)
print(id(eurotrip))
