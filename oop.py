# Первая часть
# Создай класс Hotel c атрибутами name (название отеля), location (расположение), rooms (список номеров
# в отеле)
# Создай класс Room с атрибутами room_number (номер комнаты), room_type (тип комнаты: одноместный,
# двухместный, трехместный, люкс) — используй Enum, price (цена за 1 сутки проживания), is_booked
# (забронирована или нет)
# Создай несколько экземпляров класса Room и добавь в экземпляр класса Hotel
# В классе Hotel реализуй метод для вывода на экран всех доступных номеров

# Вторая часть
# Измени модификатор доступа для поля is_booked (добавь подчеркивание)
# Добавь в класс Room метод book() — он должен бронировать комнату
# Добавь в класс Room метод cancel_booking() — он должен отменять бронирование
# Добавь в класс Room метод is_available() — он должен возвращать True/False в зависимости от атрибута
# _is_booked

# Третья часть
# Создай наследника класса Room, например, LuxuryRoom. В люксовой комнате обязательно есть джакузи,
# поэтому в классе будет специфическое поле jacuzzi_size (например, "S", "M", "L")
# В классе Hotel реализуй метод вычисления общей стоимости всех номеров за 1 день (метод должен
# перебрать все доступные номера и сложить стоимость проживания за ночь)

# 4
# Реализовать методы __repr__ и __str__ для классов Hotel, Room
# Реализовать метод __eq__ для класса Room (если у двух объектов один и тот же номер комнаты,
# следовательно — комната одна и та же)
# Так как Hotel можно представить в виде списка для объектов Room, будет здорово добавить поведение,
# специфическое для списков:
# Добавь метод __len__ в класс Hotel (должен вернуть общее количество номеров)
# Реализуй метод __iter__ в классе Hotel для возможности итерирования по комнатам (например,
# for room in hotel)
# Реализуй метод __contains__ в классе Hotel для проверки, существует ли переданный объект класса Room

from enum import Enum


class Hotel:
    def __init__(self, name: str, location: str):
        self.name = name
        self.location = location
        self.rooms = []

    def add_room(self, room: Room):
        self.rooms.append(room)

    def free_rooms(self):
        x = sum(1 for room in self.rooms if room.is_available())
        free_rooms = [room for room in self.rooms if room.is_available()]
        if free_rooms:
            print(f"Доступные номера в отеле '{self.name}' в количестве {x} штук:")
            for room in free_rooms:
                print(f"Номер {room.room_number}, тип {room.room_type.value}, цена{room.price}$")
        else:
            print(f"Отель '{self.name}' не имеет свободных номеров")

    def summa(self):
        y = sum(room.price for room in self.rooms if room.is_available())
        print(f'Общая стоимость всех свободных номеров за ночь составляет {y}$')

    def __str__(self):
        free_rooms_count = sum(1 for room in self.rooms if room.is_available())
        return (f"Отель '{self.name}' в {self.location}. "
                f"Всего номеров: {len(hotel)}, доступно: {free_rooms_count}")

    def __repr__(self):
        return f"Hotel(name={repr(self.name)}, location={repr(self.location)}, rooms_count={len(self.rooms)})"

    def __len__(self):
        return len(self.rooms)

    def __iter__(self):
        return iter(self.rooms)

    def __contains__(self, room):
        return room in self.rooms


class RoomType(Enum):
    one = 'одноместный'
    two = 'двухместный'
    three = 'трехместный'
    lux = 'люкс'


class Room:
    def __init__(self, room_number: int, room_type: RoomType, price: float):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self._is_booked = False  # свободен по умолчанию

    def book(self):  # бронь
        if self._is_booked:
            print(f"Номер {self.room_number} уже забронирован.")
        else:
            self._is_booked = True
            print(f"Номер {self.room_number} успешно забронирован.")

    def cancel_booking(self):
        if not self._is_booked:
            print(f"Номер {self.room_number} не забронирован.")
        else:
            self._is_booked = False
            print(f"Номер {self.room_number} снят с бронирования.")

    def is_available(self):
        return not self._is_booked

    def __str__(self):
        status = "доступен" if self.is_available() else "забронирован"
        return (f"Номер {self.room_number} {self.room_type.value} {status} за {self.price}$ в сутки.")

    def __repr__(self):
        return (f"Room(room_number={self.room_number}, room_type=RoomType.{self.room_type.name},"
                f"price={self.price}, _is_booked={self._is_booked})")

    def __eq__(self, other):
        if isinstance(other, Room):
            return self.room_number == other.room_number
        return False

    def __hash__(self):
        return hash(self.room_number)


class JacuzziSize(Enum):
    Small = 'S'
    Medium = 'M'
    Large = 'L'


class LuxuryRoom(Room):
    def __init__(self, room_number: int, room_type: RoomType, price: float, jacuzzi_size: JacuzziSize):
        super().__init__(room_number, RoomType.lux, price)
        self.jacuzzi_size = jacuzzi_size

    def __repr__(self):
        return (f"LuxuryRoom(room_number={self.room_number}, room_type=RoomType.{self.room_type.name},"
                f"price={self.price}, _is_booked={self._is_booked}, jacuzzi_size={self.jacuzzi_size})")


room1 = Room(1, RoomType.one, 99.8)
room2 = Room(2, RoomType.two, 199.9)
room3 = Room(3, RoomType.three, 249.9)
room4 = LuxuryRoom(4, RoomType.lux, 345.90, JacuzziSize.Large)

hotel = Hotel('Континенталь', 'Нью-Йорк')

hotel.add_room(room1)
hotel.add_room(room2)
hotel.add_room(room3)
hotel.add_room(room4)

room3.cancel_booking()
room3.book()
room1.book()
room3.cancel_booking()
room3.book()

hotel.free_rooms()
room3.cancel_booking()
hotel.free_rooms()
hotel.summa()

print()
print(hotel)
print(repr(hotel))
print(room4)
print(repr(room4))
print(room1 == room1)
print(room1 == room3)
print(f"В отеле '{hotel.name}' всего {len(hotel)} номеров.")
print("Все номера в отеле:")
for room in hotel:
    print(room)

if room4 in hotel:
    print("Номер есть в отеле!")
