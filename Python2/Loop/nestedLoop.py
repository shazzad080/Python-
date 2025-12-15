# nested loop = A loop within another loop (outer, inner)
# outer loop:
#    inner loop: 
# while x > 0:
#     while y > 0:
#         print("do something")
# for x in range(3):
#     for y in range(1,10):
#         print(y,end="")
#     print()
# while x > 0:
#     for y in range(9):
#         print("do something")
# for x in range(3):
#     while y > 0:
#         print("do something")

rows=int(input("Enter the # of rows: "))
columns=int(input("Enter the # of columns: "))
symbol=input("Enter a symbol to use: ")
for x in range(rows):
    for y in range(columns):
        print(symbol,end="")
    print()