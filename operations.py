# Задание 1
print("Задание 1")
# Поcчитай «вручную», какой результат будет у следующих выражений,
# а затем проверь себя, выполняя операции в коде и выводя результат на экране при помощи print().

a = [4, 5, 6]
b = [4, 5, 6]
print(a == b)  # True
print(a is b)  # False /создаются отдельно друг от друга

a = 15
b = 15
print(a != b)  # False
print(a is b)  # True

a = "Python"
b = "Python"
print(a == b)  # True
print(a is b)  # True /Для строковых объектов Python оптимизирует память,
# применяя механизм интернализации строк (string interning).

a = 200
b = 150
b += 50
print(a == b)  # True
print(a is b)  # True

a = 300
b = 250
b += 50
print(a == b)  # True
print(a is b)  # False /Python кеширует небольшие целые числа (обычно от -5 до 256 включительно)

a = ["10", "20", "30", "40"]
b = "20"
c = 30
print(b in a)  # True
print(not (c not in a))  # False

# Задание 2
print("Задание 2")
# Выполни следующие логические операции и выведи их результат на экран при помощи print().

x = 10

print(x > 8 and x > 25)  # False
print(x > 8 and x < 25)  # True
print(x < 8 and x < 25)  # False
print(x < 8 and x > 25)  # False

print(x > 8 or x > 25)  # True
print(x > 8 or x < 25)  # True
print(x < 8 or x < 25)  # True
print(x < 8 or x > 25)  # False

print(not (x < 8 and x < 25))  # True
print(not (x > 8 or x < 25))  # False

x = 4

print(x >= 4 and x > 16)  # False
print(x > 4 and x < 16)  # False
print(x <= 4 and x < 16)  # True
print(x < 4 and x > 16)  # False

print(x >= 4 or x > 16)  # True
print(x > 4 or x < 16)  # True
print(x < 4 or x < 16)  # True
print(x <= 4 or x > 16)  # True

print(not (x > 4 and x < 16))  # True
print(not (x <= 4 or x < 16))  # False

a = "hello"
b = ""
print(a and b)  # пустая строка
print(a or b)  # hello

a = [1, 2, 3]
b = [4, 5, 6]
print(a and b)  # [4, 5, 6]
print(a or b)  # [1, 2, 3]

# Задание 3
print("Задание 3")
# Cоздай переменные a и b со значениями True и False.
# Подумай, какой результат будет у следующих выражений, а затем проверь себя,
# выполнив эти логические операции и выведя результат на экране при помощи print().

a = True
b = False
print(a and b or not a and not b)  # False
print(not (a or b) and (a or not b))  # False
print((a and not b) or (b and not a))  # True

# Задание 4
print("Задание 4")
# Создай переменные x и y, рассчитай выражения «вручную», а затем проверь себя,
# запустив выполнение в коде и выводя результат на экране при помощи print().

x = 5
y = 10
print(y > x * x or y >= 2 * x and x < y)  # False or (True and True) = True

x = 3
y = 7
print(not (x * 2 == y or y - x < 2))  # not (False or False) = True

x = 4
y = 2
print(x > y and y != 0 or x / y > 3)  # (True and true) or False = True

# Задание 5.1
print("Задание 5.1")
# Парикмахерская работает с 9 до 18, запись на прием идет на каждый час.
# Представим, что переменная x — это час (целое число), на который хочет
# записаться клиент. Используя операторы сравнения и логические операторы,
# составь такое выражение, чтобы оно было равно True, если клиент пытается
# записаться в рабочее время, и False, если в нерабочее.

x = int(input("Введите желаемый час посещения с 9 до 17 часов: "))
print(x >= 9 and x <= 17)

# Задание 5.2
print("Задание 5.2")
# Магазин предоставляет скидку для детей и студентов (все люди до 23 лет не включительно)
# и пенсионеров (все люди старше 60 лет не включительно). Представим, что переменная
# x — это возраст покупателя. Используя операторы сравнения и логические операторы,
# составь такое выражение, чтобы оно было равно True, если покупатель получит скидку, и False, если нет.

x = int(input("Введите ваш возраст: "))
print(x < 23 or x > 60)

# Задание 6
print("Задание 6")
# Реализуй свои логические выражения для следующих ситуаций:
# 1 Составь условие, которое будет истинным только в том случае, если обе переменные не равны None
# и хотя бы одна положительная.
x = input()
y = input()
print(x is not None and y is not None and (x > 0 or y > 0))

# 2 Составь выражение, которое проверяет, что число делится на 2, но не делится на 4.
x = int(input("Введите число: "))
print(x % 2 == 0 and x % 4 != 0)

# 3 Составь сложное условие с and, or, not, и напиши комментарий к нему — почему оно
# выдаёт True или False (через строку с #)
a = 10
b = 5
c = 3
print(((a > b) and (b != c)) or not ((a + b) <= 15))  # (10>5 True and 5 != 3 True) or not (15<=15 True)
# True and True or False = True or False = True
