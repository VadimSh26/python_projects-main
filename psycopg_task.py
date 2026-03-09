# Напиши несколько функций, которые будут симулировать битву между покемонами и
# сохранять результаты в базу данных.
#    План работы
# Запроси у пользователей id двух тренеров (ввод с клавиатуры)
# Найди самого сильного покемона у каждого тренера (нужно реализовать функцию, которая будет
# запрашивать в БД самого сильного покемона, относящегося к тренеру с переданным id)
# Проведи виртуальную битву между покемонами (нужно написать функцию, которая принимает на вход
# двух покемонов, полученных на предыдущем шаге, и возвращает победителя: победитель определяется
# по параметру attack — у кого больше, тот и победил. При равном значении параметра победителя
# определяет рандом).
#    Сохрани результат в базу данных — нужно добавить новую строчку в таблицу battles и обновить
# значение win_count у покемона-победителя в таблице pokemons. Помни про необходимость транзакции!
# Выведи информацию о битве в консоль
# Напиши функцию, которая будет распечатывать на экране результат битвы.
#     Результат работы
# После запуска программы, с клавиатуры вводятся id двух тренеров, после чего программа
# записывает в БД результат битвы двух сильнейших покемонов, выводит сообщение о результате
# в консоль и завершает свою работу.

import psycopg
import random
from tzlocal import get_localzone


class PokemonBattle:
    def __init__(self, conn_params):
        try:
            self.conn = psycopg.connect(**conn_params)
            print("Успешное подключение к базе данных")
            self.battle_date = None
        except psycopg.Error as e:
            self.conn = None
            print(f"Ошибка подключения: {e}")

    def close(self):
        if self.conn:
            self.conn.close()
            print("Подключение отключено")

    def _get_strongest_pokemon(self, trainer_id):
        """Получить самого сильного покемона тренера."""
        with self.conn.cursor(row_factory=psycopg.rows.dict_row) as cur:
            cur.execute(
                "SELECT id, name, attack, trainer_id, win_count "
                "FROM pokemons WHERE trainer_id = %s "
                "ORDER BY attack DESC LIMIT 1",
                (trainer_id,)
            )
            return cur.fetchone()

    def _input_trainer_id(self, number):
        """Запросить и проверить ID тренера."""
        while True:
            try:
                trainer_id = int(input(f"Введите ID тренера {number}: "))
                pokemon = self._get_strongest_pokemon(trainer_id)
                if pokemon:
                    print(f"Выбран покемон: {pokemon['name']} (атака: {pokemon['attack']})")
                    return pokemon
                else:
                    print(f"У тренера {trainer_id} нет покемонов. Попробуйте ещё раз.")
            except ValueError:
                print("Ошибка: введите целое число.")

    def _determine_winner(self, p1, p2):
        """Определить победителя битвы."""
        if p1['attack'] > p2['attack']:
            return p1, p2
        elif p2['attack'] > p1['attack']:
            return p2, p1
        else:  # ничья — случайный выбор
            return random.sample([p1, p2], 2)

    def _save_battle(self, winner, loser):
        """Сохранить результат битвы в БД."""
        try:
            with self.conn.transaction():
                # Сохраняем битву
                self.conn.execute(f"SET TIME ZONE '{get_localzone()}'")
                self.battle_date = (self.conn.execute("""
                    INSERT INTO battles (date, trainer_winner_id, trainer_loser_id, winner, loser,
                    attacking_pok_id, winner_attack, loser_attack)
                    VALUES (NOW(), %s, %s, %s, %s, %s, %s, %s)
                    RETURNING date
                    """,
                    (
                        winner['trainer_id'], loser['trainer_id'],
                        winner['id'], loser['id'],
                        winner['id'],
                        winner['attack'], loser['attack']
                    )
                )).fetchone()['date']

                # Увеличиваем счётчик побед
                self.conn.execute(
                    "UPDATE pokemons SET win_count = win_count + 1 WHERE id = %s",
                    (winner['id'],)
                )
            self.conn.commit()
            print("Результат сохранён в базе данных.")

        except Exception as e:
            self.conn.rollback()
            print(f"Ошибка сохранения: {e}")
            raise

    def _show_result(self, winner, loser):
        """Показать результат битвы."""
        print("РЕЗУЛЬТАТ БИТВЫ")
        print(f"Победил: {winner['name']} у тренера {winner['trainer_id']}")
        print(f"Проиграл: {loser['name']} у тренера {loser['trainer_id']}")
        print(f"Дата: {self.battle_date.strftime('%Y-%m-%d %H:%M:%S')}")

    def run(self):
        if not self.conn:
            print("Нет подключения к базе данных!")
            return

        try:
            # Получаем покемонов
            pokemon1 = self._input_trainer_id(1)
            pokemon2 = self._input_trainer_id(2)

            # Проводим битву
            winner, loser = self._determine_winner(pokemon1, pokemon2)

            # Сохраняем и показываем результат
            self._save_battle(winner, loser)

            self._show_result(winner, loser)

        except Exception as e:
            print(f"Произошла ошибка: {e}")
        finally:
            self.close()


# Запуск программы
if __name__ == "__main__":
    conn_params = {
        "dbname": "pokemonbattle_db",
        "user": "pokemonbattle_user",
        "password": "123456",
        "host": "localhost",
        "port": 5432,
        "row_factory": psycopg.rows.dict_row
    }

    battle = PokemonBattle(conn_params)
    battle.run()
