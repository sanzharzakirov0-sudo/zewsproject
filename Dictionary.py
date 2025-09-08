#             # Dictionary   .   Словарь.    Создук.
#
# list = []
# dict = {"name": "Sanzhar",
#         "age":32,
#         "city":"Bizhkek",
#         }
# list.append(dict)
# print(list)

# #
# dict = {"name": "Sanzhar\n",
#         "age":"32\n",
#         "city":"Bizhkek\n",
#         }
# print(dict["name"])
# #
# people = [
#     {"name":"Санжар","age":31},
#     {"name":"Бека","age":14},
#     {"name":"Саша","age":34},
#     {"name":"Аскат","age":20}
# ]
# #
# #
# for i in people:
#     print(i["name"],"****",i["age"])


#
# people = [
#     {"name":"Санжар","age":31},
#     {"name":"Бека","age":14},
#     {"name":"Саша","age":34},
#     {"name":"Аскат","age":20}
# ]
#
# def dictionary(people):
#    for i in people:
#         print(i.values())
#
# dictionary([{"name":"Аскат","age":20}])
#
# text = {}
# a = input("введите имя")
# b = int(input("введите оценку"))
# text [a]=b
# print(text)


#
# list = []
# animals = {"herbivorous":"elephant"},{"predator":"wolf"},{"bird of prey":"eagle"}
# list.append(animals)
# print(list)
#



# people = [
#     {"name":"Arsen","age ":30,"gender":"man"},
#     {"name":"Aida","age ":22,"gander":"woman"},
#     {"name":"Maksat","age":14,"gender":"baby"}
# ]
#
# for i in people:
#
#     if i ["age"] < 18:
#         print(f"{i}не совершенно летний")
#     elif i["age"] >= 30:
#         print(f"{i} had working man")
#     elif i["age"] <= 22:
#         print(f"{i}she's the student")






#
# people = [
#     {"name":"Arsen","age":30, "gender":"man"},
#     {"name":"Aida","age":22, "gender":"woman"},
#     {"name":"Maksat","age":14, "gender":"baby"}
# ]
#
# for person in people:
#
#     if person["age"] < 18:
#         print(f"{person} the minor")
#     elif person["age"] >= 30:
#         print(f"{person} hard working man")
#     elif person["age"] <= 22:
#         print(f"{person} she's the student")







#
# dict = {"car":"автомобиль","птица":"eagle",}
# print(dict.values())

#
# dict = {"автомобиль":"bmw","птица":"eagle",}
# print(dict.keys())




# dict = {"bmw":"автомобиль","eagle":"птица","city":"город"}
# x = input("введите англиское слово")
# for i in dict:
#     if i in x:
#         print(dict[x])
#
# dict ={"appele":40,
#        "banana":70,
#        "charry":30}
# x = input("введите название")
# for i in dict:
#     if i in x:
#        print(f"{dict[x]}сом")



# dict = {}
# while True:
#     print("1 добавит контакт")
#     print("2 найти контакт по имени")
#     print("3 поосмотреть все контакты")
#     print("0 выход")
#     x = input("выберите варианты ")
#     if  x == "1":
#         name = input("введите имя")
#         phone = input("введите телефон")
#         dict[name]= phone
#         print("контакт добавлен")
#     elif x == "2":
#         x = input("введите имя")
#         print(dict[x])
#     elif  x == "3":
#        print(dict)
#     elif x != 0 :
#         print("выход")
#         break

# students = {}
# def list_students():
#     for i in range(3):
#         x = input("введите имя")
#         a = int(input("введите число"))
#         students [x] = a
#         return  students
#
# list_students()
# print([students])

#
# store = {"apple":50,
#          "banana":30,
#          "bread":40}
# list = []
# def show_Products():
#     print(store)
#
# def add_to_cart():
#     name = input("выберите товар")
#     if name in store:
#         list.append(name)
#         list.append(x)
#         print(f"{list},успешнно добавлен в корзину")
#
#
# def show_cart():
#     d = 0
#     for i in list:
#         print(f"{i}-{store[i]}сом")
#         d += store[i]
#         print(f"итого {d} сом")
# while True:
#    print(" 1 - показать магазин")
#    print("2 - Добавить в корзину")
#    print("3 - Показать корзину")
#    print("0 - Выход")
#    x = input("выборите вариант")
#    if x == "1":
#        show_Products()
#    elif x == "2":
#        add_to_cart()
#    elif x == "3":
#        show_cart()
#    elif x == "0":
#        break
#



# store = {
#     "apple": 50,
#     "banana": 30,
#     "milk": 40,
#     "bread": 80
# }
# lister = []
#
# def show_produkt():
#     for i in store:
#         print(i,"-",store[i])
# def add_too_cart():
#     b = input("введите названия товаров")
#     if b in store:
#         x = input("введите названия товаров")
#         lister.append(b)
#         lister.append(x)
#     print("товары добавлены")
# def show_cart():
#     d = 0
#     for i in lister:
#         print(f"{i} - {store[i]} сом")
#         d += store[i]
#     print(f"итого {d} сом")
# while True:
#     print("\n1 - показать товар")
#     print("2 - добавить корзину")
#     print("3 - показать корзину")
#     print("0 - выход из магазина")
#     a = input("выберите один из вареантов:")
#     if a == "1":
#         show_produkt()
#     elif a == "2":
#         add_too_cart()
#     elif a == "3":
#         show_cart()
#     else:
#         break
#




