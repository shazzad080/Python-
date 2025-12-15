# dictionary = a collection of {key:value} pairs
#         ordered and changeable. No duplicates

capitals = {"USA": "Washington D.C.",  "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}

#print(dir(capitals))
#print(help(capitals))
# print(capitals.get("USA"))
# print(capitals.get("JAPAN"))

# if capitals.get("Russia"):
#     print("That capital exist.")
# else:
#     print("That capital doesn't exist.")

# capitals.update({"Germany":"Berlin"})
# capitals.pop("China")
# capitals.popitem()
# capitals.clear()
# print(capitals)
# print(capitals.keys())
# print(capitals.values())

# for key in capitals.keys():
#     print(key)

# print(capitals.items())
for key,value in capitals.items():
    print(f"{key}: {value}")