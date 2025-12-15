x = 2
print(x == 2) # prints out True
print(x == 3) # prints out False
print(x < 3) # prints out True

name = "John" 
age = 23
if name == "John" and age == 23:
    print("Your name is John, and you are also 23 years old.")
if name == "John" or name == "Rick":
    print("Your name is either John or Rick.")
    
if name in ["John", "Rick"]:
    print("Your name is either John or Rick.")
    
statement = False
another_statement = True
if statement is True:
    # do something
    pass
elif another_statement is True: # else if
    # do something else
    pass
else:
    # do another thing
    pass

X = [1,2,3]
Y = [1,2,3]
print(X == Y) # Prints out True
print(X is Y) # Prints out False

print(not False) # Prints out True
print((not False) == (False)) # Prints out False

