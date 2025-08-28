the_sky = "blue"
radius = 5
import math
area = math.pi * radius**2
print(area)

radius = 3
volume = 4/3 * math.pi * radius**3
print(volume)
sqrt = math.sqrt
side1 = 3
side2 = 4
sidec = side1**2 + side2**2
sidecreal = int(sqrt(sidec))
print(sidecreal)

name = "Carter Brody"
name_len = len(name)
print(name_len)
first_name = "Carter"
last_name = "Brody"
name_len = len(first_name) + len(last_name)
print(name_len)

my_name = first_name + " " + last_name
print(my_name)
my_name_uc = my_name.upper()
my_name_lc = my_name.lower()
print(my_name_uc)
print (my_name_lc)


age = 18
height = 5.5
weight = 130

print (type(age), type(weight), type(height))


bmi = (weight / (height * 12)**2) * 703
print(bmi)