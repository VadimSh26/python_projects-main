# Задание 1
from operator import invert

movie_name = "Harry Potter and the Sorcerer's Stone"
year_published = 2001
kinopoisk_rate = 8.3
main_actors = ["Daniel Radcliffe", "Rupert Grint", "Emma Watson"]

print("Название фильма:", movie_name)
print("Год создания:", year_published)
print("Рейтинг на Кинороиск:", kinopoisk_rate)
print("Главние актёры:", main_actors)

# Задание 2

name = "Tom"
print(name)
name= "Bob"
print("изменил имя на", name)

# Задание 3

a=b=c=10
print("до изменения а =", a, "до изменения b =", b, "до изменения c =", c)
a+=5
b+=5
c+=5
print("после изменения а =", a, "после изменения b =", b, "после изменения c =", c)

# Задание 4

a, b, c = "Tom", "Bob", "Jake"
print("a =", a, "b =", b, "c =",c)

# Задание 5

a = 10
b= 5.5
sum_result = a+b
print("Сумма ",sum_result)
sub_result = a-b
print("Вычетание ", sub_result)
mul_result = a*b
print("Умножение ", mul_result)
div_result = a/b
print("Деление ", div_result)
pow_result = a**b
print("В степень", pow_result)
floor_div_result = a//b
print("Целочисленное деление ", floor_div_result)
mod_result = a%b
print("Остаток от деления ", mod_result)

# Задание 6

c = 6
c += 3
print(c)
c -= 2
print(c)
c /= 2
print(c)
c *= 4
print(c)

# Задание 7

name = "Python"
x = "Hello"
sum_result = x+name
print(sum_result)

mul_result = 3*name
print(mul_result)

y = 10
z = "10"
z = int(z)
sum_result = y+z
print(sum_result)