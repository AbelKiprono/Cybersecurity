# if = Do some code only IF some condition is True
#      Else do something else

age = int(input("Enter your age: "))
name = input("Enter your name: ")
if name == "":
    print("You did not enter your name!")
else:
    print(f"Hello, {name}!")
if age > 100:
    print("You are too old to sign up")
elif age >= 18:
    print("You are now signed up!")
elif age < 0:
    print("You haven't been born yet")

else:
    print("You must be 18+ to sign up!")

response = input("Would you like some food? (Y/N): ")
if response == "Y":
    print("Have some food!")
elif response == "N":
    print("Thank no food for you!")
else:
    print("Please enter Y or N")


#use of boolean
for_sale = True
if for_sale:
    print("This is for sale!")
else:
    print("This is not for sale!")



