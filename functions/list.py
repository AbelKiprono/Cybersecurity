#list = used to store multiple items in a single variable


food = ["pizza", "hamburger", "hotdog", "spaghetti"]
food[0]= "sushi"
print(food[0])

food.append("ice cream")
food.remove("hotdog")
food.pop(0)
food.insert(0, "cake")
food.sort()
food.clear()
for x in food:
    print(x)