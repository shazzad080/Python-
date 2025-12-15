# Iterables = An object/collection that can return its elements one at a time,
#             allowing it to be iterated over in a loop

# numbers = (1, 2, 3, 4, 5)
# for number in numbers:
#     print(number)

# fruits = {"apple", "orange", "banana", "coconut"}
# for fruit in (fruits):
#     print(fruit)

# name = "Bro Code"
# for character in name:
#     print(character, end=" ")

my_dictionary = {"A": 1, "B": 2, "C": 3}
for key in my_dictionary:
    print(key, end=" ") 
for value in my_dictionary.values():
    print(value, end=" ")
print()
for key, value in my_dictionary.items():
    print(key, value)