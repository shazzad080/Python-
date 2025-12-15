# Shopping cart program
foods=[]
prices=[]
total=0

while True:
  food = input("Enter a food to buy (q to quit): ")
  if food.lower() == "q":
    break
  else:
    price = float(input(f"Enter the price of a {food}: $"))
    foods.append(food)
    prices.append(price)
print("------- YOUR CART--------")
for food in foods:
    print(food)
for price in prices:
    total += price
print()
print(f"Your total is :${total}")




# foods = []
# prices = []
# total = 0

# while True:
#     food = input("Enter a food to buy (q to quit): ")
#     if food.lower() == "q":
#         break
#     else:
#         while True:
#             try:
#                 price = float(input(f"Enter the price of a {food}: $"))
#                 if price <= 0:
#                     print("Price must be greater than 0. Please try again.")
#                 else:
#                     break 
#             except ValueError:
#                 print("Invalid input. Please enter a number for the price.")


#         foods.append(food)
#         prices.append(price)

# print("------- YOUR CART --------")

# for i in range(len(foods)):
#     print(f"{foods[i]}: ${prices[i]:.2f}") 
#     total += prices[i]

# print(f"Your total is: ${total:.2f}")