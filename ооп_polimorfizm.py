from mimetypes import inited
from multiprocessing.util import sub_debug  # oop_POLIMORFIZM

# Полиморфизм это когда одно и тоже метод работает по разному в разных классах

# #
# class Bird:
#     def move(self):
#         return " птица летает в небе"
#
# class Fish:
#     def move(self):
#         return " рыба плавает в воде"
#
# class Cat:
#     def move(self):
#         return "кошка бегает на улицы"
#
#
#
# animals = [Bird(),Fish(),Cat()]
#
# for animal in animals:
#     print(animal.move())


# class Student:
#     def info(self):
#         return "я студен я учусь в универе"
#
# class Teacher:
#     def info(self):
#         return "Я преподаватель я препадаю в универе"
#
#
# peopls = [Student(),Teacher()]
# for people in peopls:
#     print(people.info())
#
#
# class Shape:
#     def area(self):
#         return 0
#
# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius = radius
#
#     def area(self):
#         return 3,14 * self.radius **2
# shapes = [Circle(3)]
# for shape in shapes:
#     print(shape.area())
#
# class Square(Shape):
#
#     def __init__(self,side):
#         self.side = side
#
#     def area(self):
#         return self.side * self.side
#
# sq = [Square(5)]
#
# for squares in sq:
#     print(squares.area())

#
# from abc import ABC
#
#
# class Animal(ABC):
#     def init(self, name, age):
#
#         self.__name = name
#         self.__age = age
#
#     def get_info(self):
#         return f"{self.__class__.__name__}: {self.__name}, {self.__age} лет"
#
#
#     def make_sound(self):
#         raise NotImplementedError("Этот метод должен быть переопределён")
#
#
# class Lion(Animal):
#     def make_sound(self):
#         print("Рррр! Я лев!")
#
#     def hunt(self):
#         print("Лев охотится!")
#
#
# class Monkey(Animal):
#     def make_sound(self):
#         print("Ууу-ааа! Я обезьяна!")
#
#     def climb(self):
#         print("Обезьяна карабкается по дереву!")
#
#
# class Snake(Animal):
#     def make_sound(self):
#         print("Шшшш! Я змея!")
#
#     def crawl(self):
#         print("Змея ползёт по земле.")
#
#
# class Zoo:
#     def init(self):
#         self.animals = []
#
#     def add_animal(self, animal):
#         if isinstance(animal,Animal):
#             self.animals.append(animal)
#         else:
#             print("Можно добавить только животное")
#
#     def show_all(self):
#         print("\nВсе животные в зоопарке:")
#         for animal in self.animals:
#             print(animal.get_info())
#
#     def make_all_sounds(self):
#         print("\nЗвуки всех животных:")
#         for animal in self.animals:
#             animal.make_sound()
#
#
#
# my_zoo = Zoo()
#
#
# lion = Lion
# monkey = Monkey
# snake = Snake
#
#
# my_zoo.add_animal(lion)
# my_zoo.add_animal(monkey)
# my_zoo.add_animal(snake)
#
# my_zoo.show_all()
#
#
# my_zoo.make_all_sounds()
#
#
# print("\nУникальные действия:")
# lion.hunt()
# monkey.climb()
# snake.crawl()
#
#
#
#
# class Product:
#     def __init__(self,name_shop,name,price,category):
#         self._name_shop = name_shop
#         self._name = name
#         self._price = price
#         self._category = category
#
#     def get_info(self):
#         print(f"Магазин:{self._name_shop}")
#         print(f"Имя:{self._name}")
#         print(f"Цена:{self._price}")
#         print(f"Котегория:{self._category}")
#
#     def get_price(self,prices):
#         self._price = prices
#
#     def set_price(self, prices):
#         if prices >= 0:
#             self._price = prices
#             print(f"ваша цена польжительная {prices}")
#
#         else:
#             print("ошибка ваша цена ниже нуля")
#
#
# class Book(Product):
#     def __init__(self,name_shop,name,price,category,auther):
#         self._name = name
#         self._price = price
#         self._category = category
#         self._auther = auther
#         self._name_shop = name_shop
#
#     def get_info(self):
#         print(f"Магазин:{self._name_shop}")
#         print(f"Имя:{self._name}")
#         print(f"Цена:{self._price}")
#         print(f"Котегория:{self._category}")
#         print(f"Автор:{self._auther}")
#
# class Electronics(Product):
#     def __init__(self,name_shop,name,price,category,brand):
#         self._name_shop = name_shop
#         self._name = name
#         self._price = price
#         self._category = category
#         self._brand = brand
#
#     def get_info(self):
#         print(f"Магазин:{self._name_shop}")
#         print(f"Имя:{self._name}")
#         print(f"Цена:{self._price}")
#         print(f"Котегория:{self._category}")
#         print(f"Бренд:{self._brand}")
#
# class Clothes(Product):
#     def __init__(self,name_shop,name,price,category,size):
#         self._name_shop = name_shop
#         self._name = name
#         self._price = price
#         self._category = category
#         self._size = size
#
#     def get_info(self):
#         print(f"Магазин:{self._name_shop}")
#         print(f"Имя:{self._name}")
#         print(f"Цена:{self._price}")
#         print(f"Котегория:{self._category}")
#         print(f"Размер:{self._size}")
#
# class List:
#     def __init__(self,product):
#         self.producte = []
#         self.producte.append("banana")
#         print(f"{product} добавлен в список " )
#
#     def cycle_info(self):
#         for products in self.producte:
#             print(products.get_info)
#
#
# pr1 = Product("Продуктовый","apple","55","fruits")
# book = Book("Книжный","Гарри Поттер и узник Азкабана","200","book","jon rolick")
# electronic = Electronics("Электроника","phone","1000","electronica","iphone")
# clothes = Clothes("nike_shop","nike","1000","shoes","42")
# lst = List("banana")
#
#
# pr1.get_info()
# print()
# pr1.set_price(100)
# print()
# book.get_info()
# print()
# electronic.get_info()
# print()
# clothes.get_info()
# print()



# class Book:
#     def _init_(self, title, author):
#         self._title = title
#         self._author = author
#
#     def get_info(self):
#         return f"Название: {self._title}, Автор: {self._author}"
#
#     def to_dict(self):
#         return {
#             'type': 'Book',
#             'title': self._title,
#             'author': self._author
#         }
#
#
# class EBook(Book):
#     def _init_(self, title, author, file_size):
#         super()._init_(title, author)
#         self.file_size = file_size
#
#     def get_info(self):
#         return f"Электронная книга - {super().get_info()}, Размер файла: {self.file_size} МБ"
#
#     def to_dict(self):
#         data = super().to_dict()
#         data['type'] = 'EBook'
#         data['file_size'] = self.file_size
#         return data
#
#
# class PaperBook(Book):
#     def _init_(self, title, author, pages):
#         super()._init_(title, author)
#         self.pages = pages
#
#     def get_info(self):
#         return f"Бумажная книга - {super().get_info()}, Страниц: {self.pages}"
#
#     def to_dict(self):
#         data = super().to_dict()
#         data['type'] = 'PaperBook'
#         data['pages'] = self.pages
#         return data
#
#
# library = []
#
#
# FILENAME = 'library.txt'
#
#
# def load_library():
#     global library
#     if os.path.exists(FILENAME):
#
#         try:
#             with open(FILENAME, 'r', encoding='utf-8') as f:
#                 data_list = json.load(f)
#                 for item in data_list:
#                     if item['type'] == 'EBook':
#                         book = EBook(item['title'], item['author'], item['file_size'])
#                     elif item['type'] == 'PaperBook':
#                         book = PaperBook(item['title'], item['author'], item['pages'])
#                     else:
#                         book = Book(item['title'], item['author'])
#                     library.append(book)
#         except (json.JSONDecodeError, KeyError):
#             print("Ошибка при загрузке данных. Файл поврежден или некорректен.")
#     else:
#
#         pass
#
#
# def save_library():
#     with open(FILENAME, 'w', encoding='utf-8') as f:
#         json.dump([book.to_dict() for book in library], f, ensure_ascii=False, indent=4)
#
#
# def add_book():
#     print("Выберите тип книги:\n1. Электронная\n2. Бумажная")
#     try:
#         choice = int(input("Введите номер: "))
#         if choice not in [1, 2]:
#             print("Некорректный выбор.")
#             return
#     except ValueError:
#         print("Ошибка ввода. Введите число.")
#         return
#
#     title = input("Введите название книги: ").strip()
#     author = input("Введите автора: ").strip()
#
#     if choice == 1:
#         try:
#             file_size = float(input("Введите размер файла (МБ): "))
#             book = EBook(title, author, file_size)
#         except ValueError:
#             print("Некорректный ввод размера файла.")
#             return
#     else:
#         try:
#             pages = int(input("Введите количество страниц: "))
#             book = PaperBook(title, author, pages)
#         except ValueError:
#             print("Некорректный ввод количества страниц.")
#             return
#
#     library.append(book)
#     save_library()
#     print("Книга добавлена успешно.")
#
#
# def show_books():
#     if not library:
#         print("Библиотека пуста.")
#         return
#     for idx, book in enumerate(library, 1):
#         print(f"{idx}. {book.get_info()}")
#
#
# def find_book():
#     search_title = input("Введите название книги для поиска: ").strip()
#     found = False
#     for book in library:
#         if book._title.lower() == search_title.lower():
#             print(book.get_info())
#             found = True
#     if not found:
#         print("Книга не найдена.")
#
#
# def remove_book():
#     remove_title = input("Введите название книги для удаления: ").strip()
#     for i, book in enumerate(library):
#         if book._title.lower() == remove_title.lower():
#             del library[i]
#             save_library()
#             print("Книга удалена.")
#             return
#     print("Книга не найдена.")
#
#
# def main():
#     load_library()
#     while True:
#         print("\nМеню:\n1. Добавить книгу\n2. Показать все книги\n3. Найти книгу\n4. Удалить книгу\n5. Выход")
#         try:
#             choice = int(input("Выберите действие: "))
#         except ValueError:
#             print("Ошибка ввода. Введите число.")
#             continue
#
#         if choice == 1:
#             add_book()
#         elif choice == 2:
#             show_books()
#         elif choice == 3:
#             find_book()
#         elif choice == 4:
#             remove_book()
#         elif choice == 5:
#             print("Выход из программы.")
#             break
#         else:
#             print("Некорректный выбор. Попробуйте снова.")
#
# if __name__ == "__main__":
#     main()
# #
# #
# #
#
# class Book:
#     def __init__(self,title,auther):
#         self.title = title
#         self.auther = auther
#
#     def get_info(self):
#         print(f"Книги:{self.title}")
#         print(f"Автор:{self.auther}")
#
# class Ebook(Book):
#     def __init__(self,title,auther,file_size):
#         self.title = title
#         self.auther = auther
#         self.file_size = file_size
#
#     def get_info(self):
#         print(f"Книги:{self.title}")
#         print(f"Автор:{self.auther}")
#         print(f"Размер:{self.file_size}")
#
# class PaperBook(Book):
#     def __init__(self,title,auther,pages):
#         self.title = title
#         self.auther = auther
#         self.pages = pages
#
#     def get_info(self):
#         print(f"Бумажная книга:{self.title}")
#         print(f"Автор:{self.auther}")
#         print(f"Страницы:{self.pages}")
#
# word = []
#
# def add_book():
#     print("\n Что добавит?")
#     print("1. Электроную книгу")
#     print("2. Бумажная книгу")
#
#     try:
#         choise = int(input("Ваш выбор:"))
#         title = input("Название:")
#         auther = input("Автор:")
#
#         if choise == 1:
#             size = int(input("Количество файла:"))
#             book = Ebook(title,auther,size)
#
#         elif choise == 2:
#             pages = int(input("Количество страниц:"))
#             book = PaperBook(title,auther,pages)
#         else:
#             print("неправилный вариант!!")
#             return
#
#         word.append(book)
#         print("Книга добавлена!")
#
#     except ValueError:
#         print("ошибка нужно вести число!!")
#
# def show_books():
#     if not word:
#         print("Библиотека пустой!")
#     else:
#         print("\n Список книг:")
#         i = 1
#         for book in word:
#             print(f"{i} {book.get_info()}")
#             i += 1
#
# def find_book():
#     name = input("\n ведите книгу для поиску:")
#     found = False
#     for book in word:
#         if book.title.lower() == name.lower():
#             print("Книга найдено:", book.get_info())
#             found = True
#         if not found:
#             print("Книга не найдено!!")
#
# def remove_book():
#     name = input("\nвведите книгу для удаление:")
#     for book in word:
#         if book.title.lower() == name.lower():
#             word.remove(book)
#             print("книига удалина!!")
#             return
#         print("книга не найдено!")
#
#
# def main():
#     while True:
#         print("\n Система управления библиотекой ")
#         print("1. Добавить книгу")
#         print("2. Показать все книги")
#         print("3. Найти книгу")
#         print("4. Удалить кингу")
#         print("5. Выход")
#
#         try:
#             choise = int(input("Ваш выбор:"))
#             if choise == 1:
#                 add_book()
#             elif choise == 2:
#                 show_books()
#             elif choise == 3:
#                 find_book()
#             elif choise == 4:
#                 remove_book()
#             elif choise == 5:
#                 print("до свидания!!")
#                 break
#             else:
#                 print("ведите число от 1 до 5")
#         except ValueError:
#             print("ошибка нужно вести число!!")
#
# if __name__ == "__main__":
#     main()









# class Book:
#     def __init__(self, title, author):
#         self._title = title
#         self._author = author
#
#     def get_info(self):
#         return f"Название: {self._title}, Автор: {self._author}"
#
#     def get_title(self):
#         return self._title
#
#
# class EBook(Book):
#     def __init__(self, title, author, file_size):
#         super().__init__(title, author)
#         self.file_size = file_size
#     def get_info(self):
#         return f"[Электронная книга] Название: {self._title}, Автор: {self._author}, Размер файла: {self.file_size} MB"
#
#
# class PaperBook(Book):
#     def __init__(self, title, author, pages):
#         super().__init__(title, author)
#         self.pages = pages
#     def get_info(self):
#         return f"[Бумажная книга] Название: {self._title}, Автор: {self._author}, Страниц: {self.pages}"
#
# library = []
#
# def add_book():
#     try:
#         print("\nКакой тип книги вы хотите добавить?")
#         print("1. Электронная книга")
#         print("2. Бумажная книга")
#         choice = input("Выбор (1/2): ")
#
#         title = input("Введите название книги: ")
#         author = input("Введите автора книги: ")
#
#         if choice == "1":
#             file_size = float(input("Введите размер файла (в MB): "))
#             book = EBook(title, author, file_size)
#         elif choice == "2":
#             pages = int(input("Введите количество страниц: "))
#             book = PaperBook(title, author, pages)
#         else:
#             print("Неверный выбор типа книги.")
#             return
#
#         library.append(book)
#         print(" Книга успешно добавлена!")
#
#     except ValueError:
#         print(" Ошибка ввода.")
#
#
# def show_books():
#     if not library:
#         print(" Библиотека пуста.")
#     else:
#         print("\n Список книг в библиотеке ")
#         for i, book in enumerate(library, 1):
#             print(f"{i}. {book.get_info()}")
#
# def find_book():
#     title = input("Введите название книги для поиска: ")
#     found = False
#     for book in library:
#         if book.get_title().lower() == title.lower():
#             print(" Найдено:")
#             print(book.get_info())
#             found = True
#     if not found:
#         print(" Книга не найдена.")
#
# def remove_book():
#     title = input("Введите название книги для удаления: ")
#     for book in library:
#         if book.get_title().lower() == title.lower():
#             library.remove(book)
#             print(" Книга удалена.")
#             return
#     print(" Книга не найдена.")
#
# def main_menu():
#     while True:
#         print("\nМеню :")
#         print("1. Добавить книгу")
#         print("2. Показать все книги")
#         print("3. Найти книгу")
#         print("4. Удалить книгу")
#         print("5. Выход")
#
#         choice = input("Выберите действие (1-5):\n ")
#
#         if choice == "1":
#             add_book()
#         elif choice == "2":
#             show_books()
#         elif choice == "3":
#             find_book()
#         elif choice == "4":
#             remove_book()
#         elif choice == "5":
#             print(" До свидания!")
#             break
#         else:
#             print(" Неверный выбор. Попробуйте снова.")
#
# if __name__ == "__main__":
#     main_menu()
























































































































