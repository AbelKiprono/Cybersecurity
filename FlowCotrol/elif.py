user_num = int(input("Enter a number: "))


if user_num < 0:
    print("The number you entered is less than 0.")
elif user_num == 0:
    print("The number entered is 0.")
elif 0 < user_num <= 100:
    print("The number entered is less than or equal to 100.")
else:
    print("The number you entered is greater than 100.")
