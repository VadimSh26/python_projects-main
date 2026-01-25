# Задание 1
# Создай глобальную переменную salt = "морская".
# Создай функцию cook_pasta() с локальной переменной salt = "поваренная".
# Выведи salt внутри функции и снаружи.
print(1)

salt = "морская"


def cook_pasta():
    salt = "поваренная"
    print(salt)


cook_pasta()
print(salt)

# Задание 2
# Создай глобальную переменную pepper = "чёрный".
# Создай функцию change_pepper() и внутри попытайся изменить значение на "красный" без global.
# Выведи значение внутри и снаружи. Объясни, что произойдёт.
print(2)

pepper = "чёрный"


def change_pepper():
    pepper = "красный"
    print(pepper)


change_pepper()
print(pepper)  # выведутся разные значения переменной, для глобальной и для локальной.

# Задание 3
# Используй задание №2: исправь код с использованием global.
# Выведи значение внутри и снаружи. Объясни, что поменялось в выводе.
print(3)

pepper = "чёрный"


def change_pepper():
    global pepper
    pepper = "красный"
    print(pepper)


change_pepper()
print(pepper)  # напечатает 2 раза красный, потому что в функции работаем с глобальной переменной.

# Задание 4
# Создай глобальную переменную oil = "оливковое"
# Создай функцию cook_salad() с локальной переменной oil = "подсолнечное".
# Выведи значение внутри и снаружи функции.
print(4)

oil = "оливковое"


def cook_salad():
    oil = "подсолнечное"
    print(oil)


cook_salad()
print(oil)

# Задание 5
# Создай глобальную переменную eggs = 10.
# Создай функцию use_eggs() и внутри попытайся уменьшить значение на 1 без global.
# Выведи результат и объясни, что произойдёт при запуске.
print(5)

# eggs = 10
#
# def use_eggs():
#     eggs -= 1
#     print(eggs)

# use_eggs()  # выдаст ошибку, потому что не объявлена локальная переменная eggs

# Задание 6
# Используй задание №5: исправь код добавлением global. # Объясни, что поменялось.
print(6)

eggs = 10


def use_eggs():
    global eggs
    eggs -= 1
    print("Ответ: ", eggs)


use_eggs()  # использую глобал, мы работаем в функции с глобальной переменной, поэтому всё работает

# Задание 7
# Создай функцию make_marinade() с переменной sauce = "кисло-сладкий".
# Создай вложенную функцию add_secret_ingredient() и внутри попытайся изменить sauce на
# "соевый" без nonlocal. Выведи результат работы функций make_marinade()
# и add_secret_ingredient(). Объясни, что произойдёт.
print(7)


def make_marinade():
    sauce = "кисло-сладкий"

    def add_secret_ingredient():
        sauce = "соевый"
        print(sauce)

    add_secret_ingredient()
    print(sauce)


make_marinade()  # у каждой функции своя переменная souce, поэтому разный результат

# Задание 8
# Используй задание №7: исправь код добавлением nonlocal.
# Объясни, что поменялось в выводе.
print(8)


def make_marinade():
    sauce = "кисло-сладкий"

    def add_secret_ingredient():
        nonlocal sauce
        sauce = "соевый"
        print(sauce)

    add_secret_ingredient()
    print(sauce)


make_marinade()  # нонлокал позволил нам работать с переменной функции (энклозинг) из под субфункции.

# Задание 9
# Создай функцию main_recipe() с переменной spice = "карри".
# Создай вложенные функции step() и detail_step().
# В detail_step() измени spice на "паприка" с использованием nonlocal.
# Выведи изменённое в функции detail_step() значение spice на экран.
print(9)


def main_recipe():
    spice = "карри"

    def step():
        def detail_step():
            nonlocal spice
            spice = "паприка"

        detail_step()

    step()

    print(spice)


main_recipe()

# Задание 10
# Создай функцию recipe() и внутри неё вложенную функцию inner().
# Попробуй создать новую переменную new_ing = "шоколад" через nonlocal.
# Вызови функцию recipe() и объясни, что произойдёт при запуске.
print(10)

# def recipe():
#     def inner():
#         nonlocal new_ing
#         new_ing = "шоколад"
#
#     inner()


# recipe()             # питон не может найти переменную new_ing во внешней функции
# она должна существовать во внешней функции

# Задание 11
# Создай функцию prepare() с переменными main_ing = "томат" и spice = "базилик".
# Создай вложенную функцию adjust() и внутри измени spice на "орегано" через nonlocal.
# Объясни, что произойдёт при запуске со значениями переменных.
print(11)


def prepare():
    main_ing = "томат"
    spice = "базилик"

    def adjust():
        nonlocal spice
        space = "орегано"
        print(space)

    adjust()


prepare()  # при запуске вложенной функции, переменная во внешней функции изменится.

# Задание 12
# Создай функцию pantry() с переменной stock = {"sugar": 5}.
# Создай вложенную функцию update_stock() и внутри увеличь stock["sugar"] через nonlocal.
# Выведи значение переменной.
print(12)


def pantry():
    stock = {"sugar": 5}

    def update_stock():
        nonlocal stock
        stock["sugar"] = 7

    update_stock()
    print(stock)


pantry()

# Задание 13
# Создай глобальную переменную flour = "пшеничная".
# Создай функцию bake_cake() с переменной flour = "кукурузная".
# Создай вложенную функцию step().
# Выведите flour в разных областях.
print(13)

flour = "пшеничная"


def bake_cake():
    flour = "кукурузная"

    def step():
        print(flour)

    print(flour)
    step()
    print(flour)


print(flour)
bake_cake()
print(flour)

# Задание 14
# Создай функцию make_dough() с переменной yeast = "сухие".
# Создай вложенную функцию activate_yeast() и внутри присвой yeast = "живые" без nonlocal.
# Выведи значение yeast на экран.
print(14)


def make_dough():
    yeast = "сухие"

    def activate_yeast():
        yeast = "живые"

    activate_yeast()
    print(yeast)


make_dough()

# Задание 15
# Создай глобальную переменную sugar = 100.
# Создай функцию bake() и внутри попытайся увеличить sugar без global.
# Объясни, что произойдёт при запуске.
print(15)

# sugar = 100
#
#
# def bake():
#     sugar += 10
#
#
# bake()  # ошибка, ищет локальную переменную, которой нет

# Задание 16
# Создай глобальную переменную spice = "паприка".
# Создай функцию outer() с переменной spice = "карри" и вложенную функцию inner().
# Выведи spice внутри inner().
# Объясни, из какой именно области видимости переменных значение, выведенное на экран.
print(16)

spice = "паприка"


def outer():
    spice = "карри"

    def inner():
        print(spice)

    inner()


outer()  # сперва ищет в локал, потом в энклозинг (отсюда), потом в глобал, потом в буилте.
print(spice) # напечатает глобальную версию space
