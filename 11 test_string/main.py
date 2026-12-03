# my_list = [1, 5, 6, 7]
# # for i in my_list:
# #     print("el of list", i)

# my_string = str(my_list)
# # for char in my_string:
# #     print("el of string", char)

# new_list = list(my_string)
# print(new_list)


# my_string = "Hello word!"
# # print(my_string[2:-3])
# my_string_copy = my_string[:]
# my_string_copy = my_string

# count = 100

# my_char = "-" * count
# my_char = "-" * count
# my_char = "-" * count
# my_char = "-" * count
# my_char = "-" * count
# print(my_char)

# my_string = "Hello"
# repl_string = my_string * 20
# print(repl_string)


# a = int(input("Введіть початок проміжку: "))
# b = int(input("Введіть кінець проміжку: "))
# c = int(input("Введіть дільник: "))

# count = 0
# numbers = []
# for i in range(a, b+1):
#     if i % c == 0:
#         count += 1
#         numbers.append(i)

# message = f"Така к-ть чисел ділиться на число {c} у проміжку від {a} до {b}: {count}.\nА саме: {numbers}"
# print(message)


password = input("Введи свій пароль: ")
if len(password) <= 6:
    print("Пароль занадто короткий")
    quit()

if "password" in password.lower():
    print("Пароль не може містити слово 'password' у паролях")
    quit()

if len(password) > 9:
    print("Такий пароль не підходить")
    quit()

is_digit = False
is_char = False
for char in password:
    if char.isdigit():
        is_digit = True
    else:
        is_char = True

    if is_char and is_digit:
        print("Такий пароль підходить")


print("Такий пароль не відповідає вимогам")