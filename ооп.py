    # ооп(объектно орентированное програмирование) объктиге багытталган програмалоо

#
# ооп :  Класс : Талаа(fields), методтор(methods),объекты(objets):
#     прицыпы ооп:
#            инкапсуляция,Наследование,Полиморфизм,Aбстракция,:.

                     # SOLID:
#
#    solid = это аббревиатура 5 принцепов в ооп помогают писать более простой и чистый код в ооп.
# solid :
# S = Single Responsebility (принцип единственной ответственности )
# O = Open closed Pinciple(принцип открытости и закрытости)
# L = Liskov Subsitation (подклассы не должны не чего ломать)
# I =interface Sogregation (чем один большой интерфейс разделить на мелкие игтерфейси)
# D = Dependency Inversion (модули не должны зависить от друг от друга толька через абстракцию)

# Getter Setter - это:
#
#
# Getter - бул маалыматты жабык учурда:
#
# Setter  бул маалыматты озгорту:



# #
# class Car:
#     model = "impreza"
#     marka = "subaru"
#     year = 2000
#     color = "black"
#
#
#     def start(self):
#         print("car in starting")
#     def stop(self):
#         print("car in atoping")
#     def move(self):
#         print("car in moving")
# subaru = Car()
# subaru.start()
# subaru.move()
# subaru.stop()



#
# class Man:
#     name = "Daniel"
#     height = 185
#     weigth =  65
#     skin_color = "black"
#
#
#     def Start(self):
#         print("man in starting")
#
#
#     def sit(self):
#         print("man in sit_down")
#
#
#     def move(self):
#         print("man in moving")
# Daniel = Man()
# Daniel.Start()
# Daniel.sit()
# Daniel.move()

# class People:
#     name = "Artur"
#     Surname = "Unkulov"
#     age = 21
#
#
#
#     def get_up(self):
#         print("Artur get_up")
#
#     def breakfast(self):
#         print("Artur go to breakfast")
#
#
# people = People()
# people.get_up()


#
# class Car:
#     def  __init__(self,model,color,marka,age):
#         self._model = model
#         self.color = color
#         self.marka = marka
#         self.age = age
#
#     def start(self):
#         print(f"{self._model}-{self.marka} is starting")
#
#     def move(self):
#         print(f"{self._model}-{self.marka} is moving")
#
#     def stop(self):
#         print(f"{self._model}-{self.marka} is stoping")
#
# bmw = Car ("x7","black","bmw","2024")
# mers = Car("Sclass","silver","bens","2000")
# mers.start()
# bmw.start()


#
# class Man:
#     def __init__(self,name,age,height, color):
#         self.name = name
#         self.age = age
#         self.height = height
#         self.color = color
#
#
#     def start(self):
#         print(f"{self.age}-{self.color} is starting")
#
#     def move(self):
#         print(f"{self.age}-{self.color} is moving")
#
#     def stop(self):
#         print(f"{self.age}-{self.color} is stoping")
#
# baby = Man("beka","14","174","blue")
# man = Man ("Argen","28","178","yellow")
# baby.start()
# man.start()
# baby.move()
# man.move()
# baby.stop()
# man.stop()




#
# def calculator(first_num: int,second_num:int,operation:str) -> int:
#     match operation:
#         case '+':
#             return (first_num + second_num)
#         case '-':
#             return (first_num - second_num)
#         case '*':
#             return (first_num * second_num)
#         case '/':
#             return (first_num // second_num)
#         case _:
#             raise ValueError(f"{operation}:нету такого операции")
# print(calculator(90,89,'*'))
#
# def calculator(first_num: int,second_num:int,operation:str) -> int:
#     match operation:
#         case '+':
#             print(first_num + second_num)
#         case '-':
#             print(first_num - second_num)
#         case '*':
#             print(first_num * second_num)
#         case '/':
#             print(first_num / second_num)
#         case _:
#             raise ValueError(f"{operation}:нету такого операции")
# calculator(90,89,'*')



#
# class Car:
#     def  __init__(self,model,color,marka,age):
#         self.__model = model
#         self.color = color
#         self.marka = marka
#         self.age = age
#     def get(self):
#         return self.__model
#
# bmw = Car ("x7","black","bmw","2024")
# mers = Car("Sclass","silver","bens","2000")
# print(bmw.get())

#
# class Car:
#     def  __init__(self,model,color,marka,age):
#         self.__model = model
#         self.__color = color
#         self.marka = marka
#         self.age = age
#     def get(self):
#         return self.__model,self.__color
#
# bmw = Car ("x7","black","bmw","2024")
# mers = Car("Sclass","silver","bens","2000")
# print(bmw.get())


# class Car:
#     def __init__(self,model,color):
#         self.__model = model
#         self.__color = color
#     def get(self):
#         return self.__model,self.__color
#     def set(self,new_model,new_color):
#         self.__model = new_model
#         self.__color = new_color
# bmw = Car("x7","black")
# bmw.set("x5","purple")
# print(bmw.get())


# class Student:
#     def __init__(self,grade=0):
#         self.__grade = grade
#     def  get_grade(self):
#         return self.__grade
#     def set_grade(self,new_grade):
#         if  1<= new_grade  <= 5:
#             self.__grade = new_grade
#         else:
#             print("Недопустимая оценка!!!")
# student = Student(3)
# student.set_grade(6)
# print(student.get_grade())



#
# class BankAccount:
#     def __int__(self,balance):
#         self.__balance = balance
#     def get_balance(self):
#         return f"ваш общий баланс:{self.__balance}"
#     def deposit(self,amount):
#         if 1<= amount<= 1000:
#             self.__amount = amount
#             print(f"сумма добавлена:{self.__amount +self.__balance}")
#         else:
#             print("отрицательное число")
#     def withdraw(self,new_amount):
#         if new_amount > 0:
#             self.__amount = new_amount
#             print(f"сумма снято:{self.__amount - self.__balance}")
#         else:
#             print("баланс меньше нуля:{self.__amount -1}")
#     def display_balance(self)

# class BankAccount:
#     def __init__(self,balance):
#         self.__balance = balance
#     def get_balance(self):
#         return f"На балансе было:{self.__balance}"
#     def deposit(self,amount):
#         if 1<= amount <= 1000:
#           self.__amount = amount
#           print(f"Сумма добавлена:{self.__amount + self.__balance}")
#         else:
#           print("Отрицательное число")
#     def withdraw(self,new_amount):
#         if new_amount > 0:
#              self.__amount = new_amount
#              print(f"Сумма снято:{self.__amount - self.__balance}")
#         else:
#              print(f"Баланс меньше нуля:{self.__amount-4}")
#     def display_balance(self,current_balance):
#         self.__amount = current_balance
#         return f"Общая сумма { self.__amount}"
#
# bankaccount = BankAccount(50)
# bankaccount.deposit(1000)
# bankaccount.withdraw(-4)
# bankaccount.display_balance(1500)
# print(bankaccount.get_balance())



























































































