# nested loops =    the "inner loop" will finsh all it's itaretions before finishing one iteration of the outer loop

rows = int(input("How many rows?: "))
columns = int(input("How many columns?: "))
symbol = input("Enter a symbol to use: ")
for i in range(rows):
    for j in range(columns):
        print(symbol, end="")
    print()