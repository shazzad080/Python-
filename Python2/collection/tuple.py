# Tuple() ordered and unchangeable. Duplicates OK. FASTER

fruits = ("apple", "orange", "banana", "banana", "coconut")
# print(fruits[::-1]) 
# print(dir(fruits))      
# print(help(fruits))                                                                                   
# print(len(fruits))
# print("apple"in fruits)
# print("pineapple"in fruits)
# print(fruits.index("apple"))
print(fruits.count("banana"))
print(fruits)
for fruit in fruits:
    print(fruit)