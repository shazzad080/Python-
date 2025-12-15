primes = [2, 3, 5, 7]
for prime in primes:
    print(prime)
print("End-1")
# Prints out the numbers 0,1,2,3,4
for x in range(5):
    print(x)
print("End-2")
# Prints out 3,4,5
for x in range(3, 6):
    print(x)
print("End-3")
# Prints out 3,5,7
for x in range(3, 8, 2):
    print(x)
print("End-4")
# Prints out 0,1,2,3,4
count = 0
while count < 5:
    print(count)  
    count += 1  # This is the same as count = count + 1
print("End-5")
# Prints out 0,1,2,3,4
count = 0
while True:
    print(count) 
    count += 1
    if count >= 5:
        break
print("Break")
# Prints out only odd numbers - 1,3,5,7,9
for x in range(10):
    # Check if x is even
    if x % 2 == 0:
        continue
    print(x) 
print("Continue")

