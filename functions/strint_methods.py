#name = input("Enter your full name: ")
#phone_number = input("Enter your phone number: ")
#result = len(name)

#result = name.find("A") # finds the first occurence of a character

#result = name.rfind("c") #Last occurence
#name = name.capitalize() #Only first later

#name = name.upper() # all

#name = name.lower()

#result = name.isdigit()
#result = name.isalpha()
#result = phone_number.count("-")
#phone_number = phone_number.replace("-", "")

#print(phone_number)
#print(help(str))


#Excercises

#Validate user input excercise
# 1. username not more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits


username = input("Enter a username: ")
username.find(" ")
username.isalpha()

if  len(username) > 12:
    print("Your usernname can't be more than 12 characters.")
elif not username.isalpha():
    print("Your username can't contain numbers.")
elif not username.find(" ") == -1:
    print("Your username can't contain spaces.")
else:
    print(f"Welcome {username}")
