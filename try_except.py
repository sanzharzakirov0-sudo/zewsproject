# try_except - это для выявление ошибки или поймать ошибку.
# try:
#     a = 10
#     b = 0
#     c =a/b
#     print(f"resulr{c}")
#
# except  ZeroDivisionError:
#     print("ноль не делится")


# try:
#      x = int(input("введите текст"))
#      print(x)
# except ValueError:
#     print("введите число а не буквы")

# try:
#     x = int(input("введите делитель"))
#     result = 10/x
#     print("10 деленное на",x,"равно",result)
# except ZeroDivisionError:
#     print("ошибка: ноль не делится")
# except ValueError:
#     print("ошибка: нужно ввести число")
# except SyntaxError:
#     print("ошибка в синтаксисе")
#
# numbers = [10,20,30]
# x = int(input("введите индекс"))


# try:
#     nambers = [10,20,30]
#     x = int(input("введите индекс32"))
#     print(nambers[x])
# except IndexError:
#     print("введите тоько 0-1-2!!!")
# except ValueError:
#     print("введите только числы!!!")


# try:
#     x = int(input("введите возраст"))
#     print("вам будет столько через 20 лет",x+20)
# except ValueError:
#     print("введите только числа")

# try:
#     x = int(input("введите число с 1 до 10"))
#     print(100/x)
# except ValueError:
#     print("введите только целые числа!")
# except ZeroDivisionError:
#     print("ноль не делиться")
# except Exception as e:
#     print("другие ошибки")

#
# while True:
#     try:
#         x  = int(input("введите число!"))
#         x = x + 1
#         if x > 10 or 10 < x:
#             print("")
#
#


# x = 0
# i = 0
# while i < 10:
#     try:
#         a = int(input("Ввести число от 1 до 10:"))
#         if a < 1 or a > 10:
#             raise ValueError("Введите числа от 1 до 10!!!")
#         x += a
#         i += 1
#     except ValueError as e:
#             print(f"Ошибка: {e}.Попробуйте снова.")
#             print(f"Общая сумма:{x}")

# def word(x):
#     for i in x:
#         print(i)
# print(word( "pyton"))


# def word(x):
#     i = 0
#     while i < 5:
#         print(x[i])
#         i += 1
# print(word("python"))

















