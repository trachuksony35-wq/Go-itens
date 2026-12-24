numbers = [2, 4, 1, 9, 14]
# new_numbers = []
# for number in numbers:
#     new_numbers.append(number + 10)


# new_numbers = [number + 10 for number in numbers]
# print(new_numbers)

# def my_fun(x):
    # x += 10
    # x /= 8
    # x **= 2
    # return x

# new_numbers = list(map(my_fun, numbers))
# print(new_numbers)


numbers = [-7, 5, 9, -10, -150, 65]
# new_numbers = []
# for number in numbers:
#     if number > 0:
#         new_numbers.append(number)

# new_numbers = list(filter(lambda x: x > 0, numbers))
# new_numbers = [number for number in numbers if number > 0]

# def my_func(number):
#     number += 10
#     return number > 0

# new_numbers = list(filter(my_func, numbers))


# print(numbers)

# strings = ["Hello", "Horld", "pYthOn", "iS", "aWesoMe"]
# new_strings = list(map(lambda s: s.upper(), strings))
# print(new_strings)


# products = ["Table", "CHAIR", "Desk", "SHELF"] 
# new_products = list(map(lambda p: p.capitalize(), products))
# print(new_products)

# numbers = [34, -2, 0, 39, -8, 42, -99]
# new_numbers = [number for number in numbers if number < 0]
# print(new_numbers)


# string_numbers = ["4", "11", "-20", "39", "0"]
# int_list = list(map(lambda x: str(int(x) + 10), string_numbers))
# print(int_list)

# new_numbers = []
# for s_number in string_numbers:
#     s_number = int(s_number)
#     s_number += 10
#     new_numbers.append(str(s_number))

# print(new_numbers)


# inter_products = products_1 & products_2
# inter_products = products_1.intersection(products_2)

# dif_products = products_1.difference(products_2)

# print(all_products)
# print(uniq_products)
# print(inter_products)
# print(dif_products)


# my_set = set(["Сіль", "Цукор", "Шпроти", "Картопля"])
# my_set.add("Хліб")
# my_set.remove("Цукор")
# my_set.discard("Молоко")
# print(my_set)


# clients_a = {"Олександр", "Артем", "Дмитро", "Максим"}
# clients_b = {"Артем", "Матвій", "Єгор", "Дмитро"}


# clients_a = {"Олександр", "Артем", "Дмитро", "Максим"}
# clients_b = {"Артем", "Матвій", "Єгор", "Дмитро"}
# all_clients = clients_a | clients_b
# print(all_clients)


#hometask
celsius = [-300, 0, 15, 25, 36.6, 100]

valid_celsius = filter(lambda c: c >= -273.15, celsius)
fahrenheit = list(map(lambda c: round(c * 1.8 + 32, 1), valid_celsius))
print(fahrenheit)  
#2
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = filter(lambda x: x % 2 == 0, numbers)
squares = list(map(lambda x: x ** 2, even_numbers))
print(squares)  

#3
sentence = "Python is a great programming language"

words = sentence.split()
word_lengths = list(map(len, words))
print(word_lengths)


#4
names = ["Anna", "John", "Anna", "Kate", "Alex", "John"]


unique_names = filter(lambda name: names.count(name) == 1, names)
full_names = list(map(lambda name: f"{name} Smith", unique_names))

print(full_names)  
