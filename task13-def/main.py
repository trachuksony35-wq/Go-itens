# text1 = "Hello, "
# text2 = "World!"

# def sum_text(text1, text2):
#     print(text1 + text2)

# sum_text(text1, text2)

def print_fig(a: int, b: int) -> None:
    print("*" * a)
    for _ in range(b-2):
        print("*" + " " * (a - 2) + "*")
    print("*" * a)

print_fig(51, 51)




