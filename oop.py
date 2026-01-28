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

from enum import Enum


class Hotel:
    def __init__(self, name: str, location: str):
        self.name = name
        self.location = location
        self.rooms = []

    def add_room(self, room: Room):
        self.rooms.append(room)

    def free_rooms(self):
        free_rooms = [room for room in self.rooms if room.is_available()]
        if free_rooms:
            print(f'В {self.name} свободных номеров {len(free_rooms)}: {free_rooms}')
        else:
            print(f'{self.name} не имеет свободных номеров')

    def summa(self):
        y = 0
        for item in self.rooms:
            y += item.price
        print(f'Общая стоимость всех номеров за ночь составляет {y}$')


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
            print(f"Комната {self.room_number} уже забронирована.")
        else:
            self._is_booked = True
            print(f"Комната {self.room_number} успешно забронирована.")

    def cancel_booking(self):
        if not self._is_booked:
            print(f"Комната {self.room_number} не забронирована.")
        else:
            self._is_booked = False
            print(f"Комната {self.room_number} снята с бронирования.")

    def is_available(self):
        return not self._is_booked

    def __repr__(self):
        return f"(Номер-{self.room_number}, {self.room_type.value}, за {self.price}$ в сутки)"


class JacuzziSize(Enum):
    Small = 'S'
    Medium = 'M'
    Large = 'L'


class LuxuryRoom(Room):
    def __init__(self, room_number: int, room_type: RoomType, price: float, jacuzzi_size: JacuzziSize):
        super().__init__(room_number, RoomType.lux, price)
        self.jacuzzi_size = jacuzzi_size

    def __repr__(self):
        return (f"(Номер-{self.room_number}, {self.room_type.value}, размер джакузи {self.jacuzzi_size.value},"
                f" за {self.price}$ в сутки,)")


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
