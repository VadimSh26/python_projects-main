# Задание 2

my_list = [1, 2, 3, 4, 5]
print(my_list, type(my_list))
my_list[0] = 5
print(my_list, type(my_list))

# Задание 3

my_tuple = (1, 2, 3, 4, 5)
print(my_tuple, type(my_tuple))
# my_tuple[0]=5
# print(my_tuple, type(my_tuple))

# Задание 4

my_set = {1, 2, 3, 4, 5}
print(my_set, type(my_set))

# Задание 5

new_set = set(my_list)
print(new_set, type(new_set))
# дубликаты удаляются в сетах

# Задание 6

my_dict = {"июнь": 30, "июль": 31, "август": 31}
print(my_dict, type(my_dict))

# Задание 7

my_range = range(1, 11)
print(my_range, list(my_range), type(my_range))

# Задание 8

a, b = 15, "25"
sum_result = a + int(b)
print(sum_result, type(sum_result))

password_letters = "mypassword"
password_digits = 1234
password = password_letters + str(password_digits)
print(password, type(password))
