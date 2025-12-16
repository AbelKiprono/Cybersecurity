#logical operator = evaluatet  multuple conditins (or, and, not)
#                  or  = at least one condition must be True
#                   and =  both conditions must be True
#                  =  inverts the condition (not False, not True)

temp = 20
Is_raining = True

if temp > 35 or temp < Is_raining:
    print("The outdoor event is cancelled")

else:
    print("The outdoor event is still scheduled")

Is_sunny = True
if temp >= 28 and Is_sunny:
    print("I's is HOT outside 😂😂")
    print("It is SUNNY ")
elif temp <= 0 and Is_sunny:
    print("I's is COLD outside 😂😂")
    print("It is SUNNY ")
elif