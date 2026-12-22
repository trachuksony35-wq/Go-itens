# def a_plus_b(a, b):
#     return a + b

# # def a_plus_b(a , b): return a + b
# # a_plus_b(3, 5)

# a_plus_b = (lambda a, b: a + b)(3, 5)

# a_plus_b = (lambda a, b: a + b)(3, 5)

# func = lambda a, b: a ** b
# print(func(4, 3))

# # func = lambda a: a ** 2
# # func = lambda a: a * a

# # func = lambda a: a ** 3

# func = lambda x, y: (x + y) / 2
# print(func(9, 5))

# def my_func(x, y):
#     return (x + y) / 2

# func = lambda c: c + 273
# print(func(25))

# hypotenuse = lambda a, b: (a ** 2 + b ** 2) ** 0.5
# print(hypotenuse(3, 4))

# import math


# func = lambda a, b: math.sqrt(math.pow(a, 2) + math.pow(b, 2))
# print(func(3, 4))
# math.cos()
# math.sin()
# math.tan()

# is_multiple = lambda a, b: a % b == 0

# print(is_multiple(10, 5))   
# print(is_multiple(10, 3))  
# print(is_multiple(24, 6))   
# print(is_multiple(7, 2))    

# func = lambda a: a % 4 == 0 or(a % 100 == 0 and a % 400 == 0)
# print(func(2024))


max_of_three = lambda a, b, c: max(a, b, c)
print(max_of_three(10, 25, 17))  
