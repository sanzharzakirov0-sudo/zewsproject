 #             Data structure
 # 3) structure
 # 1) list           []
 # 2) dict           {}
 # 3) set            {}

#
# c - читаеться си только тогда когда перед ним буквы i , e, y:
#
# c -читается как к тогда когда передним стоят не глассные буквы:

#
# set = {2,3,2,6,8,1,1,1,1,"apple","Apple"}
# print (set)

# name_list=["Amantur","Maksat","amntur","Maksat"]
# print(set(name_list))

# name = []
# for i in range(15):
#     a = input("введите слово")
#     name.append(a)
#     print(set(name))
#     b = name
#     print(len(b))
#
 #
#
# def unique_positive_number(*args):
#      positive_number = [i for i in args if i > 0]
#      unical = set(positive_number)
#      return   sorted(unical)
#
#
# print(unique_positive_number(21,-10,74,79,-1,21,-41,79,-12,-8,94,-1))
#
# def text_list(*args):
#    text = [i for i in args if len (i) > 3]
#    b = set(text)
#    return (set(b))
# print(text_list("cat","namber","run","cat","blue"))
#
# list = ["Anara","Bakay","Samat","Akylai""Bakay"]
# a=[i for i in list  if  i.startswith("B")]
# print(a)

# def text_list(*args):
#     text = {i : len(i) for i in args if len (i) > 3}
#     return text
# print(text_list("milk","run","green"))

#
# def  nambers(*args):
#     b = set()
#     i = 0
#     args = list(args)
#     while  i <len(args):
#         num = args[i]
#         if num % 2 == 0 and num > 10 :
#               b.add(num)
#         i += 1
#     return b
#
# print(nambers(12,8,18,13,11,10,14,2,17,3))


#
#
# def add_student():
#     students = []
#
#     for i in range(5):
#         name = input("введите имя ученика")
#         students.append(name)
#     print(f"ученика  добавил")
# def mark_a_visit(students):
#     b = set()
#     while True:
#         x = input(" кто посетил урок")
#         if x == "стоп":
#             break
#
#         elif x in  students:
#             b.add(x)
#
#             print("посещаемость отмечено")
#
#          else:
#             print("нет токого")
# def display_attendence_absenteesm(students,b):
#     all_students = set(students)
#     version = all_students - b
#     print("посищение студента",(b if all_students in students else "не кто"))
#     print("не посещяемые",(all_students if version in b else "не кто"))
#     print(f"количество не посещяемых{b}-{all_students}")
#
#
# devfision = add_student()
# funk = mark_a_visit(devfision)
# display_attendence_absenteesm(devfision,funk )




#
# def nambers(*args):
#     positive = 0
#     negative = 0
#     for i in args:
#         if i > 0:
#            positive += 1
#         elif i < 0:
#             negative += 1
# nambers(12,-5,54,13,78,-71,)
# print(f"числа{positive}")




# students = []
# b = set()
# def add_student():
#
#   for i in range(5):
#     name = input("введите имя ученика")
#     students.append(name)
#   print(f"ученика  добавил")
#
# def mark_a_visit():
#
#   while True:
#     x = input(" кто посетил урок")
#     if x == "стоп":
#       break
#     elif x in students:
#       b.add(x)
#       print("посещаемость отмечено")
#     else:
#       print("нет такого")
#
#       return b
#
# def display_attendence_absenteesm():
#   all_students = set(students)
#   version = all_students - b
#   print(f"посищяемые студенты {b}")
#   print(f"пропускающие {version}")
#
#
#
# add_student()
# mark_a_visit()
# display_attendence_absenteesm()





#
# def analize_grades(*args,**kwargs):
#















































