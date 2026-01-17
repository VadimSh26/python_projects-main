# Блок 1. Фитнес-трекер
# Задание 1.1. Напиши функцию daily_reminder(), которая без аргументов выводит сообщение:
# 'Не забудь выпить воду и сделать растяжку сегодня!' и ничего не возвращает. Вызови функцию.
print(1.1)


def daily_reminder():
    print('Не забудь выпить воду и сделать растяжку сегодня!')


daily_reminder()

# Задание 1.2. Напиши функцию log_sleep(), которая принимает количество часов сна и выводит
# сообщение, но ничего не возвращает. Вызови функцию с любым количеством сна.
print(1.2)


def log_sleep(a: int):
    print(f'Принято {a} часов')


log_sleep(7)

# Задание 1.3. Напиши функцию calculate_water_intake(weight, age), которая принимает
# вес (в кг) и возраст (в годах), а затем возвращает рекомендуемое количество воды
# в литрах в день. Вызови функцию три раза с разными возрастами, подходящими под все условия
# # Формула:
# # если возраст < 30 лет: вес × 40 мл
# 30–55 лет: вес × 35 мл
# старше 55 лет: вес × 30 мл
# Итог разделить на 1000, чтобы получить литры.
print(1.3)


def calculate_water_intake(weight: int, age: int):
    if age < 30:
        weight *= 40
    elif 30 <= age <= 55:
        weight *= 35
    else:
        weight *= 30
    liters_day = weight / 1000
    print(f'Нужно пить {liters_day:.1f} литров в день')
    return liters_day


calculate_water_intake(85, 29)
calculate_water_intake(85, 33)
calculate_water_intake(85, 56)

# Задание 1.4. Напиши функцию track_mood(), которая выводит: ("Ваше настроение: <mood>. "
# "Уровень энергии: <energy>/10.") и ничего не возвращает. У функции должны быть значения
# по умолчанию: mood='Хорошее', energy=7. Вызови функцию 2 раза: с переданными аргументами и без.
print(1.4)


def track_mood(mood='Хорошее', energy=7):
    print(f"Ваше настроение: {mood}. Уровень энергии: {energy / 10}")


track_mood('Великолепное', 9)
track_mood()

# Задание 1.5. Напиши функцию list_healthy_habits(), которая принимает любое количество привычек
# и выводит их маркированным списком (см. пример ниже). Вызови функцию с несколькими привычками.
# Полезные привычки:
# - Привычка1
# - Привычка2
print(1.5)


def list_healthy_habits(*ards):
    print('Полезные привычки:')
    for item in ards:
        print(f'- {item}')


list_healthy_habits('Спорт', 'Сон', 'Пунктуальность', 'Опрятность')

# Задание 1.6. Напиши функцию health_summary(), которая принимает различные метрики здоровья
# (например, сон, вода, шаги) и выводит каждую в формате:
# sleep: 7 hours
# water: 2 liters
# steps: 8000
# Вызови функцию с несколькими метриками.
print(1.6)


def health_summary(**kwargs):
    for key, value in kwargs.items():
        print(f'{key}: {value}')


health_summary(sleep='7 hours', water='2 liters', steps=8000)

# Задание 1.7. Напиши функцию bmi() с аннотацией типов, которая принимает вес (в кг) и рост
# (в метрах) и возвращает индекс массы тела (BMI), рассчитанный по формуле:
# BMI=вес/(рост**2). Вызови функцию.
print(1.7)


def bmi(weight, height):
    bmi = weight / height ** 2
    print(f'Ваш BMI: {bmi:.1f}')
    return bmi


bmi(85, 1.8)

# Блок 2. Кино и сериалы
# Задание 2.1. Напиши функцию movie_night_reminder(), которая без аргументов выводит сообщение:
# "Не забудь устроить себе вечер кино!" и ничего не возвращает. Вызови функцию.
print(2.1)


def movie_night_reminder():
    print("Не забудь устроить себе вечер кино!")


movie_night_reminder()

# Задание 2.2. Напиши функцию print_movie_rating(), которая принимает название фильма и рейтинг
# (от 1 до 10) и выводит сообщение:  "Фильм <movie> получил оценку <rating>/10." и ничего не
# возвращает. Вызови функцию.
print(2.2)


def print_movie_rating(movie: str, rating: int):
    print(f'Фильм {movie} получил оценку {rating}/10')


print_movie_rating("1+1", 8)

# Задание 2.3. Напиши функцию calculate_watch_time(episodes, duration), которая принимает
# количество серий и продолжительность одной серии в минутах и возвращает общее время просмотра
# в минутах. Вызови эту функцию и отобрази её результат на экране в следующем виде:
# "Общее время просмотра: {minutes} минут".
print(2.3)


def calculate_watch_time(episodes: int, duration: int):
    minutes = episodes * duration
    print(f'Общее время просмотра: {minutes} минут')


calculate_watch_time(12, 45)

# Задание 2.4. Напиши функцию plan_movie_session(), которая выводит сообщение:
# "Фильм на сегодня: {movie}, а закуска к фильму: {snack}."  У функции должны быть значения по
# умолчанию: movie="Inception", snack="попкорн". Вызови функцию 2 раза: с переданными аргументами
# и без.
print(2.4)


def plan_movie_session(movie="Inception", snack="попкорн"):
    print(f'Фильм на сегодня: {movie}, а закуска к фильму: {snack}')


plan_movie_session(movie="Matrix", snack="чипсы")
plan_movie_session()

# Задание 2.5. Напиши функцию list_favorite_movies(), которая принимает любое количество
# фильмов и выводит их список в формате:
# Любимые фильмы:
# - Фильм1
# - Фильм2
print(2.5)


def list_favorite_movies(*args):
    print('Любимые фильмы:')
    for movie in args:
        print(f'- {movie}')


list_favorite_movies('Terminator', 'Insomnia', 'Nothing to Lose', 'Maverick', 'The Favourite')

# Задание 2.6. Напиши функцию prepare_movie_night(snack="попкорн", *movies), которая принимает
# обязательный аргумент snack с значением по умолчанию "попкорн" и принимает произвольное
# количество названий фильмов через *movies. Функция также должна выводить сообщение про выбор
# закуски в следующем виде: "Ты выбрал закуску: <snack>", а также выводить список выбранных
# фильмов. Если фильмы не переданы — вывести: "Фильмы пока не выбраны."
# Пример вывода списка на экран, если фильмы заданы:
# Ты выбрал закуску: пицца
# Запланированные фильмы:
# - Титаник
# - Аватар
# - Джокер
print(2.6)


def prepare_movie_night(snack="попкорн", *movies):
    print(f'Ты выбрал закуску: {snack}')
    if len(movies) > 0:
        print(f'Запланированные фильмы:')
        for movie in movies:
            print(f'- {movie}')
    else:
        print('Фильмы пока не выбраны')


prepare_movie_night('пицца', 'Титаник', 'Аватар', 'Джокер')
print()
prepare_movie_night('пицца')

# Задание 2.7. Напиши функцию series_info(), которая принимает различные детали о сериале
# (название, сезоны, жанр и т.д.) и выводит каждую деталь в формате:
# title: Breaking Bad
# seasons: 5
# genre: Crime, Drama
# Вызови функцию и распечатай на экране результат.
print(2.7)


def series_info(**kwargs):
    for key, value in kwargs.items():
        print(f'{key}: {value}')


series_info(title='Breaking Bad', seasons=5, genre='Crime, Drama')

# Задание 2.8. Напиши функцию average_episode_duration() с аннотацией типов, которая принимает
# общее время просмотра и количество серий, и возвращает среднюю продолжительность одной серии.
# Вызови функцию и распечатай на экране результат.
print(2.8)


def average_episode_duration(all_time: int, episodes: int):
    average_time = all_time / episodes
    print(f'Средняя продолжительность серии: {average_time} минут')


average_episode_duration(254, 8)

# Задание 2.9. Напиши функцию movie_marathon_plan(), которая выводит напоминание о киновечере,
# используя функцию movie_night_reminder(), и выводит информацию о фильме и закуске, используя
# plan_movie_session(). Для вызова plan_movie_session() использовать любой фильм и вид закуски
# по желанию.
print(2.9)


def movie_night_reminder():
    print("Напоминание: сегодня вечером состоится кинопросмотр!")


def plan_movie_session(movie, snack):
    print(f"Вас ждёт просмотр фильма {movie} с закуской {snack}")


def movie_marathon_plan():
    movie_night_reminder()
    plan_movie_session('Need For Speed', 'ролы')


movie_marathon_plan()
