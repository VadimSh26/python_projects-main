# Блок 1. Работа с элементами словаря
# Исходные данные

trip = {
    "tourist": {"name": "Anna", "lastname": "Moreau", "country": "France", "age": 32},
    "plan": {"Italy": "Rome", "France": "Paris", "Germany": "Berlin", "Ireland": "Dublin"},
    "costs": {"flight": 330, "hotel": 650, "meals": 100, "museums": 120}
}

# Задание 1.1. Выведи все ключи вложенного словаря tourist, длина которых больше 4 символов.
print(1.1)

for key in trip["tourist"]:
    if len(key) > 4:
        print(key)

# Задание 1.2. Получи из вложенного словаря plan только те ключи, которые начинаются на 'F' или ‘G’.
print(1.2)

for key in trip["plan"]:
    if key[0] == "F" or key[0] == "G":
        print(key)

# Задание 1.3. Найди и выведи все пары ключ-значение из вложенного словаря tourist, где значение
# является строкой и содержит более 5 символов.
print(1.3)

for key, value in trip["tourist"].items():
    if type(value) == str and len(value) > 5:
        print(f"{key}: {value}")

# Задание 1.4. Выведи на экран план посещённых городов в следующем виде:
# 1. Страна: {страна}, город: {город}
# 2. Страна: {страна}, город: {город}
print(1.4)

for i, key in enumerate(trip["plan"]):
    print(f"{i + 1}. Страна: {key}, город: {trip["plan"][key]}")

# Задание 1.5. Выведи на экран отсортированный вложенный словарь tourist.
print(1.5)

print(sorted(trip["tourist"].items()))

# Задание 1.6. Подсчитай, сколько значений в словаре plan короче 6 символов.
print(1.6)

x = 0
for value in trip["plan"].values():
    if len(value) < 6:
        x += 1
print(x)

# Задание 1.7. Пройдись по значениям словаря plan и выведи те, в которых есть буква 'e'.
print(1.7)

for value in trip["plan"].values():
    if "e" in value.lower():
        print(value)

# Задание 1.8. Найди сумму всех числовых значений словаря costs, если значение больше 100.
print(1.8)

x = 0
for value in trip["costs"].values():
    if value > 100:
        x += value
print(x)

# Задание 1.9. Создай список строк ключ -> значение, но только если ключ начинается с 'I' или
# значение содержит 'a' в словаре plan.
print(1.9)

spisok = []
for key, value in trip["plan"].items():
    if key[0] == "I" or "a" in value:
        spisok.append([key, value])
print(spisok)

# Задание 1.10. Проверь, содержится ли значение 'Rome' среди значений словаря plan и если да —
# выведи соответствующий ключ.
print("1.10")

for key, value in trip["plan"].items():
    if value == "Rome":
        print(key)

# Блок 2. Работа с методами словаря
# Задание 2.1. Добавь в раздел tourist новый ключ "email" со значением "anna.moreau@example.com".
print(2.1)

trip["tourist"]["email"] = "anna.moreau@example.com"
print(trip["tourist"])

# Задание 2.2. Обнови значение "age" в разделе tourist, прибавив к нему 1.
print(2.2)

trip["tourist"]["age"] += 1
print(trip["tourist"])

# Задание 2.3. С помощью update() добавь в раздел costs ключ "transport" со значением 60.
print(2.3)

trip["costs"].update({"transport": 60})
print(trip["costs"])

# Задание 2.4. Добавь в план поездки ещё одну страну — "Spain": "Barcelona".
print(2.4)

trip["plan"].update({"Spain": "Barcelona"})
print(trip["plan"])

# Задание 2.5. Удали ключ "museums" из раздела costs с помощью метода pop() и сохрани его значение
# в переменную.
print(2.5)

xpop = trip["costs"].pop("museums")
print(trip["costs"], xpop)

# Задание 2.6. Удали последний добавленный элемент из раздела plan методом popitem().
print(2.6)

trip["plan"].popitem()
print(trip["plan"])

# Задание 2.7. Очисть раздел tourist и проверь, пуст ли он (c помощью проверки на bool).
print(2.7)
# print(bool(trip["tourist"]))
trip["tourist"].clear()
print(bool(trip["tourist"]))

# Задание 2.8. Создай копию раздела costs, сохрани её в переменную backup_costs, а затем измени значение
# ключа "hotel" в копии на 500. Отобрази на экране раздел costs и скопированный раздел backup_costs.
print(2.8)

backup_costs = trip["costs"].copy()
backup_costs["hotel"] = 500
print(trip["costs"])
print(backup_costs)

# Задание 2.9. С помощью метода setdefault() добавь ключ "phone" со значением "+7-123-456-7890" в раздел
# tourist, только если он ещё не существует.
print(2.9)

trip["tourist"].setdefault("phone", "+7-123-456-7890")
print(trip["tourist"])

# Задание 2.10. Удали ключ "France" из раздела plan.
print("2.10")

trip["plan"].pop("France")
print(trip["plan"])

# Задание 2.11. Обнови раздел costs, увеличив все значения на 10% с помощью словарного метода update()
# и генератора.
print(2.11)

# trip["costs"].update((key, round(value * 1.1)) for key, value in trip["costs"].items())
# print(trip["costs"])

trip["costs"] = {key: round(value * 1.1) for key, value in trip["costs"].items()}
print(trip["costs"])

# Задание 2.12. Перепиши раздел plan, оставив только те города, названия которых начинаются с буквы 'D'.
print(2.12)

trip["plan"] = {key: value for key, value in trip["plan"].items() if value[0] == "D"}
print(trip["plan"])

# Задание 2.13. Поменяй ключи и значения раздела plan местами.
print(2.13)

trip["plan"] = {key: value for value, key in trip["plan"].items()}
print(trip["plan"])

# Задание 2.14. Создай поверхностную копию словаря trip с помощью copy.copy() и сохрани в переменную
# trip_shallow. Создай глубокую копию словаря с помощью copy.deepcopy() и сохрани в переменную trip_deep.
# Затем:
# измени в trip_shallow["costs"]["hotel"] значение на 700
# измени в trip_deep["costs"]["flight"] значение на 290
# Вывести значения trip["costs"], trip_shallow["costs"], trip_deep["costs"].
print(2.14)

import copy

trip_shallow = trip.copy()
trip_deep = copy.deepcopy(trip)
trip_shallow["costs"]["hotel"] = 700
trip_deep["costs"]["flight"] = 290
print(trip["costs"])
print(trip_shallow["costs"])
print(trip_deep["costs"])

# Блок 3. Применение dict comprehensions
# Исходные данные
# # Словарь cities хранит себе среднюю стоимость проживания за ночь в евро.

cities = {'Paris': 250, 'Berlin': 180, 'Rome': 200, 'Madrid': 170, 'Vienna': 190}

# Задание 3.1. Создай новый словарь, в котором цены будут указаны со скидкой 10%.
print(3.1)

citiesSale = {key: round(value * 0.9, 2) for key, value in cities.items()}
print(citiesSale)

# Задание 3.2. Создай новый словарь, включающий только те города, где цена за ночь меньше 200 евро.
print(3.2)

cities200 = {key: value for key, value in cities.items() if value < 200}
print(cities200)

# Задание 3.3. Создай словарь, где ключи — города в нижнем регистре, а значения — цены без изменений.
print(3.3)

cities_r = {key.lower(): value for key, value in cities.items()}
print(cities_r)

# Задание 3.4. Создай словарь, где ключи — длина названия города, а значения — списки городов
# с такой длиной названия.
print(3.4)
cities = {'Paris': 250, 'Berlin': 180, 'Rome': 200, 'Madrid': 170, 'Vienna': 190}

cities34 = {len(key): [city for city in cities if len(city) == len(key)]
            for key, value in cities.items()}

print(cities34)

# Задание 3.5. Создай словарь, где ключ — город, а значение — строка: "Дорого" если цена > 200, иначе
# "Приемлемо".
print(3.5)

cities35 = {key: ("Дорого" if value > 200 else "Приемлемо") for key, value in cities.items()}
print(cities35)
