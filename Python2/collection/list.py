# collection = single "variable" used to store multiple values
# List = [] ordered and changeable. Duplicates OK
# Set = {} unordered and immutable, but Add/Remove OK. NO duplicates
# Tuple() ordered and unchangeable. Duplicates OK. FASTER

fruits = ["apple", "orange", "banana", "banana", "coconut"]
# print(fruits[::-1]) 
# print(dir(fruits))      
# print(help(fruits))                                                                                   
# print(len(fruits))
# print("apple"in fruits)
# print("pineapple"in fruits)
# fruits[2]="Pineapple"
# fruits.append("Pineapple")
# fruits.remove("apple")
# fruits.insert(0,"Pineapple")
# fruits.sort()
# fruits.reverse()
# fruits.clear()
# print(fruits.index("apple"))
print(fruits.count("banana"))
print(fruits)
# for fruit in fruits:
    # print(fruit)
