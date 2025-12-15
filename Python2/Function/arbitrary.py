# *args = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-arguments
#              * unpacking operator
#              1. positional 2. default 3. keyword 4. ARBITRARY

# def add(*args):
#     total = 0
#     for arg in args:
#         total += arg
#     return total

# print(add(1, 2, 3, 7, 2))

# def display_name(*args):
#     for arg in args:
#         print(arg,end=" ")
# display_name("Dr", "Lol", "Nothing", "Lula", "Fusiguru")

def print_address(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

print_address(street="123 Fake St.",
              apt="32",
              city="Detroit",
              state="MI",
              zip="54321")