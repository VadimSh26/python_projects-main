# Блок 1. Работа с исключениями

books = [
    "Гордость и предубеждение",
    "Мастер и Маргарита",
    "Три товарища",
    "Сто лет одиночества",
    "Унесённые ветром",
    "Тень горы",
    "Цветы для Элджернона",
    "О дивный новый мир",
    "Норвежский лес",
    "Имя розы",
]

catalog = {
    "Джейн Остин": "Гордость и предубеждение",
    "Михаил Булгаков": "Мастер и Маргарита",
    "Эрих Мария Ремарк": "Три товарища",
    "Габриэль Гарсиа Маркес": "Сто лет одиночества",
    "Умберто Эко": "Имя розы",
}

total_pages = 1200
days = 0

# Задание 1.1. Напиши функцию task_1(total_pages, days), внутри которой выполняется целочисленное
# деление total_pages на days. Затем обработай исключение и в finally выведите сообщение о
# завершении расчёта.
# Вызови функцию дважды:
# вызвать с total_pages и days
# поменять days на 10 и вызвать снова
print(1.1)


def task_1(total_pages, days):
    try:
        x = total_pages / days
    except ZeroDivisionError:
        print('Ошибка: деление на ноль невозможно (except ZeroDivisionError)')
    else:
        print(f'Успешно! Результат: {x}')
    finally:
        print('Расчёт завершен')


# task_1(total_pages, days)
task_1(total_pages, 10)

# Задание 1.2. Напиши функцию task_2(books, ind), в которой получи название книги из списка books
# по индексу. Обработай исключение, в блоке else выведите найденный элемент, в finally выведи
# отметку о завершении работы со списком.
# Вызови функцию дважды:
# books, ind=15
# books, ind=5
print(1.2)


def task_2(books, ind):
    try:
        x = books[ind]
    except IndexError:
        print('IndexError — выход за границы списка/строки!!!')
    else:
        print(f'Успешно! Результат: {x}.')
    finally:
        print('Работа со списком завершена!')


# task_2(books, 15)
task_2(books, 5)

# Задание 1.3. Напиши функцию task_3(books, ind), в которой преобразовывается название книги в
# число через int(), и обработай исключение. Вызови функцию с любым индексом от 0 до 9.
print(1.3)


def task_3(books, ind):
    try:
        x = int(books[ind])
        print('Преобразование прошло успешно')
    except ValueError:
        print('ValueError — неверный тип значения !!!')


task_3(books, 8)

# Задание 1.4. Напиши функцию task_4(books, days), которая в переменную result сохраняет сумму
# books и days. Затем обработай исключение и в finally выведи отметку о завершении получения суммы.
# Вызови функцию.
print(1.4)


def task_4(books, days):
    try:
        result = books + days
    except TypeError:
        print('TypeError: — операция с неподходящим типом!!!')
    finally:
        print('Завершение получения суммы.')


task_4(books, 5)

# Задание 1.5. Напиши функцию task_5(catalog, author), которая получает из словаря catalog название
# книги по ключу author. Затем обработай исключение, в else выведи найденное название, в finally выведи
# отметку о завершении поиска.
# Вызови функцию дважды:
# catalog, author = 'Михаил Булгаков'
# catalog, author ='Сергей Довлатов'
print(1.5)


def task_5(catalog, author):
    try:
        x = catalog[author]
    except KeyError:
        print('KeyError — ключ отсутствует в словаре!!!')
    else:
        print(x)


task_5(catalog, author='Михаил Булгаков')
task_5(catalog, author='Сергей Довлатов')

# Задание 1.6. Напиши функцию task_6(), внутри которой обратись к несуществующей переменной penalty_rate,
# обработай исключение. Вызови функцию.
print(1.6)


def task_6():
    try:
        print(penalty_rate)
    except NameError:
        print('NameError — переменная/функция не определена!!!')


task_6()

# Задание 1.7. Напиши функцию task_7(), внутри которой импортируется модуль recommendations_engine,
# обработай исключение. Вызови функцию.
print(1.7)


def task_7():
    try:
        import recommendations_engine
    except ModuleNotFoundError:
        print('Библиотека не найдена!!!')


task_7()

# Задание 1.8. Напиши функцию task_8(books, book_idx_str, mult), где book_idx_str — индекс книги в виде
# строки, mult — любое число. Внутри неё преобразуй строковый индекс book_idx_str в целое число,
# получите элемент из списка books по этому индексу, умножь этот индекс на параметр mult.
# Затем обработай все исключения одним блоком, в else выведи найденную книгу и произведение,
# в finally выведи отметку о завершении работы функции. Вызови функцию четыре раза:
print(1.8)


def task_8(books, book_idx_str, mult):
    try:
        x = int(book_idx_str)
        y = x * mult
        print(books[x], y)
    except (ValueError, TypeError, NameError):
        print('Ошибки !!!')


    finally:
        print('Работа функции завершена.')


task_8(books, book_idx_str="2", mult=3)
print()
task_8(books, book_idx_str="три", mult=3)
print()
task_8(books, book_idx_str="5", mult="4")
print()
task_8(books, book_idx_str="5", mult=None)
