import math

#x = 9.9
#print(math.pi)
#print(math.e)

#result = math.sqrt(x)
#result = math.ceil(x)
#result = math.floor(x)
#print(result)


# circumference of a circle


radius = float(input("Enter the radius of a circle: "))
a = float(input("Enter the side A: "))
b = float(input("Enter the side B: "))
c = math.sqrt(a **2 + b ** 2)
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2

print(f"The circumference is: {round(circumference, 3)}cm and the area of the circle is: {round(area, 4)}cm^2")
print(f"Side C = {c}")