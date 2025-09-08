from tkinter.font import names

# ооп - наследование (мурастоо)
# 2 типа - родительский клас, подкласс




# #
# class Animals:
#     def init(self,eyes,legs,color,tails,teeth,voice):
#         self.eyes = eyes
#         self.legs = legs
#         self.color = color
#         self.tails = tails
#         self.teeth = teeth
#         self.voice = voice
# class Dog(Animals):
#     def init(self,eyes,legs,color,tails,teeth,voice,breed,name):
#         self.eyes = eyes
#         self.legs = legs
#         self.color = color
#         self.tails = tails
#         self.teeth = teeth
#         self.voice = voice
#         self.breed = breed
#         self.name = name
#     def eyeses(self):
#         return "color eyes: brown\n"
#     def legss(self):
#         return f"{self.name}: дай лапу\n"
#     def colors(self):
#         return "color dog: white\n"
#     def voices(self):
#         print (f"\n{self.voice}- voice -{self.voice}\n")
# dog = Dog("brown",
#           "4",
#           "black",
#           "high_teil",
#           "sharp teeth",
#           "Gaf",
#           "avcharka",
#           "Rex")
# dog.voices()
# print(dog.colors())
# print(dog.legss())
# print(dog.eyeses())


# class Animals:
#     def __init__(self,eyes,legs,color,teils,teeth,voice):
#         self.eyes = eyes
#         self.legs = legs
#         self.color = color
#         self.teils = teils
#         self.teeth = teeth
#         self.voice = voice
#
#
# class Dog(Animals):
#     def __init__(self,eyes,legs,color,teils,teeth,voice,breed,name):
#         self.eyes = eyes
#         self.legs = legs
#         self.color = color
#         self.teils = teils
#         self.teeth = teeth
#         self.voice = voice
#         self.breed = breed
#         self.name = name
#
#
#
#
#     def eyese(self):
#         print( "color eyes, brown")
#     def legse(self):
#         print(f"{self.name} дай лапу")
#     def colors(self):
#         print( "color dog brown")
#     def voices(self):
#         print(f"{self.name} voice {self.voice}")
#
#
# dog = Dog("brown","4","brown","high_teil","swarp teeth","gaf gaf",""
#          "avcharka","resk")
#
#
# dog.voices()
# dog.eyese()
# dog.legse()
# dog.colors()


# class Student:
#     def __init__(self,name,surname):
#         self.name = name
#         self.surname = surname
#
# class SchoolStudent(Student):
#     def __init__(self,name,surname,grade):
#         self.name = name
#         self.surname = surname
#         self.grade = grade
#     def info(self):
#         return f"имя:{self.name}, фамилия:{self.surname}, класс:{self.grade}"
#
# class UneverStudent:
#     def __init__(self,name,surname,age,faculte):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self.faculte = faculte
#     def info(self):
#         return f"имя:{self.name}, фамилия:{self.surname}, возраст:{self.age}, факультет:{self.faculte}"



#
# people = SchoolStudent("иван","дубровсий","11а")
# print(people.info())
#
# student = UneverStudent("иван","дубровский","19","медитцина")
# print(student.info())








# class Student:
#     def init(self,name,surname):
#         self.name = name
#         self.surname = surname
# class SchoolStudent(Student):
#     def init(self,name,surname,grade):
#         self.name = name
#         self.surname = surname
#         self.grade = grade
#     def info(self):
#         return f"\nимя:{self.name}\n фамилия:{self.surname}\n класс:{self.grade}\n"
# class UneverStudent:
#     def init(self,name,surname,age,faculte):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self.faculte = faculte
#     def info(self):
#         return f"имя:{self.name}\n фамилия:{self.surname}\n возраст:{self.age}\n факультет:{self.faculte}"
# people = SchoolStudent("Алена","Федоровна","11А")
# print(people.info())
# student = UneverStudent("Алена","Федоровна","18","банковское дело")
# print(student.info())
#

#
# class Animals():
#     def __init__(self,eyes,teil,heart,color):
#         self.eyes = eyes
#         self.teil = teil
#         self.heart = heart
#         self.color = color
#
# class Dog(Animals):
#     def __init__(self,eyes,teil,heart,color,name):
#         self.eyes = eyes
#         self.teil = teil
#         self.heart = heart
#         self.color = color
#         self.name = name
#     def voice(self):
#         return f"{self.name} gaf gaf"
#     def comand(self):
#         return f"{self.name}sitdown"
# class Lion(Animals):
#     def __init__(self,eyes,teil,heart,color,name):
#         self.eyes = eyes
#         self.teil = teil
#         self.heart = heart
#         self.color = color
#         self.name = name
#     def shades(self):
#         return f"{self.name} yellow"
#     def voice(self):
#         return f"{self.name} he growls"
#
#
#
#
# lion = Lion("brown","longest","prowerful","yellow","lion")
#
# print(lion.shades())
# print(lion.voice())
#
# #
# # #
# class Register:
#     def __init__(self,name,surname,password,email):
#         self.name = name
#         self.surname = surname
#         self.password = password
#         self.email = email
#     def seccesfull(self):
#         return f"{self.password} успешно прошли регистрацию"
#     def error_password(self):
#         return f"{self.password} не правильный пароль или логин"
# class login(Register)
#     def
#         return f"{self.name} успешно прошли регистрацию"
#     def error_login(self):
#         return f"{self.name} не правильный имя"
# user = Register("Alex","Antonovich","1234","Anton@gmail.com")
# print(user.error_password())
# print(user.login())
# print(user.error_login())
#
# class Devaice:
#     def __init__(self,brend,model,price):
#         self.brend = brend
#         self.model = model
#         self.price = price
#     def infi(self):
#         return f"{self.brend}"
#     def tur_on(self):
#         return f"{self.brend}"
# class Phone(Devaice):
#     def __init__(self,brend,model,price,call):
#         self.brend = brend
#         self.model = model
#         self.price = price
#         self.call = call
#     def make_call(self):
#         return f"{self.call} +996 555 57 46 55 позванит на номер "
#     def info_phone(self):
#         return f"{self.brend}\n{self.model}\n{self.model}\n{self.price}"
# class Laptop(Devaice):
#     def __init__(self, brend, model, price, codes):
#         self.brend = brend
#         self.model = model
#         self.price = price
#         self.codes = codes
#     def cod(self):
#         return f"{self.codes} можно писать коды"
#     def info_laptop(self):
#         return f"{self.brend}\n{self.model}\n{self.model}\n{self.price}"
#
# phone = Phone("\nSmsung","Galaxy S-16","75000","+996 555 57 46 55")
# laptop = Laptop("\nMacbook","Macbook Pro","120000","phyton,java")
# print(phone.make_call())
# print(phone.info_phone())
# print(laptop.cod())
# print(laptop.info_laptop)
# # #
# class Plant:
#     def __init__(self,name,height):
#         self.name = name
#         self.height = height
#     def info(self):
#         return f"{self.name}\n{self.height}"
# class Vegetable(Plant):
#     def __init__(self,name,height,color):
#         self.name = name
#         self.height = height
#         self.color = color
#     def grow(self):
#         return f"{self.name}\n {self.height}\n{self.color} цвет"
# class Fruit(Plant):
#     def __init__(self,name,height,taste):
#         self.name = name
#         self.height = height
#         self.taste = taste
#     def reipen(self):
#         return f"{self.name}\n{self.height}\n{self.taste} созревает"
# vegetable = Vegetable ("pumpkin","17cm","orenge")
# print(vegetable.grow())
# fruit =Fruit ("banana","2,5cm","not sweet")
# print(fruit.reipen())


# class User:
#     def __init__(self,username, email):
#         self.username = username
#         self.email = email
#
#     def info(self):
#        return f"{self.username} это ваш гмаил {self.email}"
#
#     def permissions(self):
#         return ["read"]
#
#
# class Admin(User):
#     def __init__(self, username, email, level):
#         self.username = username
#         self.email = email
#         self.level = level
#
#     def info(self):
#         return f"админ {self.username} гмаил {self.email} и его левел {self.level}"
#
#     def permissions(self):
#         return ["write", "delete", "ban"]
#
#
# class Moderator(User):
#     def __init__(self, username, email):
#         self.username = username
#         self.email = email
#
#     def permissions(self):
#        return ["ban"]
#
#     def info(self):
#        return f"{self.username} это мадератор"
#
#
# class Regularuser(User):
#     def __init__(self, username, email):
#         self.username = username
#         self.email = email
#
#     def info(self):
#         return f"{self.username} вы обычный ползoватель"
#
#
# admin = Admin("admin","admin1gmail.com","6")
# moderator = Moderator("moderator","moderatoraman.com")
# regular = Regularuser("user","user3gmail.com")
#
# users = [admin, moderator, regular]
#
# for user in users:
#     print(user.info())
#     print("права", user.permissions())

#
#
# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def get_info(self):
#         return f"{self.name}\n{self.age}"
#     def celebrate_birthday(self):
#         return f"{self.age}"
# class Student(Person):
#     def __init__(self,name,age,course,grade):
#         self.name = name
#         self.age = age
#         self.course = course
#         self.grade = grade
#     def study(self):
#         return f"{self.course} "
#     def add_grade(self):
#         return f"{self.grade}"
# class Teacher(Person):
#     def __init__(self,name,age,subject):
#         self.name = name
#         self.age = age
#         self.subject = subject
#         self.student_list = []
#     def info_teach(self,student):
#         return f"{self.name}"
#     def teach(self):
#         return f"предмет {self.subject}\nимя преподавателя  {self.name}"
#     def add_student(self,student):
#         self.student_list.append(student)
# class HeadTeacher(Person):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def teachers(self):
#         Teacher.info_teach()
#
#     def manage(self):
#         return f"я управляю преподавателями"
# class Admin(Person):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def information_admin(self):
#         return f"имя админа{self.name}\nвозраст админа{self.age}"
#
# person = Person("Max","21")
# student1 = Student("Alex","24"," 4 курс","4")
# teacher = Teacher("Piter","40","history")
# admin = Admin("Anna","45")
#
# print(person.get_info())
# print(student1.study())
# print(teacher.teach())
# print(admin.information_admin())









































































































