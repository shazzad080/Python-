# len = float(input("Enter length:"))
# wid = float(input("Enter width:"))
# area = len*wid
# print(f"The area is: {area}cm^2")     

item = input("What item would you like to buy?:")
price = float(input("What is the price?:"))
quantity = int(input("how many would you like?"))
total = price*quantity
print(f"You have bought {quantity} x {item}/s")
print(f"Your total is: {total} $")