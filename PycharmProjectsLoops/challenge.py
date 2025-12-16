print("Please enter a positive integer: ")
num = int(input())
count = 0
sum = 0
while count > 0:
    sum = num + count
    count += 1
    if count == num:
        break
    print(sum)
