astring = "Hello world!"
astring2 = 'Hello world!'
print("single quotes are ' '") # Output = single quotes are ' '

print(len(astring)) # Output = 12

print(astring.index("o")) # Output = 4
print(astring.count("l")) # Output = 3

print(astring[3]) # Output = l
print(astring[-2]) # Output = d

print(astring[3:7]) # Output = lo w
print(astring[3:]) # Output = lo world!
# The general form is [start:stop:step]
print(astring[3:7:1]) # Output = lo w
print(astring[3:7:2]) # Output = l
print(astring[3:7:3]) # Output = lw
print(astring[3:11:3]) # Output = lwl
#  reverse a string
print(astring[::-1]) # Output = !dlrow olleH
# converted to uppercase and lowercase
print(astring.upper()) # Output = HELLO WORLD!
print(astring.lower()) # Output = hello world!

print(astring.startswith("Hello")) # Output = True
print(astring.endswith("asdfasdfasdf")) # Output = False

afewwords = astring.split(" ")
print(afewwords) # Output = ['Hello', 'world!']

