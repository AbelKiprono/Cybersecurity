# Initialize the database and knowbase arrays
database = ["Croaks", "Eat Flies", "Shrimps", "Sings"]
knowbase = ["Frog", "Canary", "Green", "Yellow"]

# Function to display available facts for selection
def display_facts():
    print("\nX is: \n1. Croaks \n2. Eat Flies \n3. Shrimps \n4. Sings")
    print("Select an option:", end=' ')

# Main function that implements forward chaining logic
def main():
    print("-----Forward Chaining-----")
    display_facts()

    # Get user input and ensure it's a valid number
    try:
        x = int(input())
    except ValueError:
        print("\n---Invalid input! Please select a valid option between 1 and 4.")
        return

    if x == 1 or x == 2:
        print("Chance of Frog")
    elif x == 3 or x == 4:
        print("Chance of Canary")
    else:
        print("\n---Invalid Option! Please select a valid option between 1 and 4.")
        return

    # If the option is valid (between 1 and 4), display more details
    print("\nx is:", database[x - 1])
    print("\nColor is: \n1. Green \n2. Yellow")
    print("Select color option:", end=' ')

    try:
        k = int(input())
    except ValueError:
        print("\n---Invalid input! Please select either option 1 or 2 for color.")
        return

    # Match the selected fact and color to the correct object
    if k == 1 and (x == 1 or x == 2):  # Frog and Green
        print("Yes, it is", knowbase[0], "and color is", knowbase[2])
    elif k == 2 and (x == 3 or x == 4):  # Canary and Yellow
        print("Yes, it is", knowbase[1], "and color is", knowbase[3])
    else:
        print("\n---Invalid Knowledge Database! Please select valid options.")

# Run the program
if _name_ == "_main_":
    main()