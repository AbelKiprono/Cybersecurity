# input() = A function that prompts the user to enter data
#           Returns the entered data as a string

name = input("Enter your name: ")
print("Hello, your name is " + name + ".")
age = int(input("How old are you?:"))
#age = int(age)
age = age + 1

fav_num = input("What is your favorite number?")
print(type(name))
print("Your favorite number is " + fav_num + ".")
# Removed invalid code
print(f"You are {age} years old.")
print(type(fav_num))
# Removed invalid commented-out code