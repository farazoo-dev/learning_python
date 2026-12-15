cities = ["karachi", "islamabad", "lahore", "lahore", "islamabad", "karachi"]

unique = set(cities)
print(unique)
unique.add ("multan")
unique.add ("faisalabad")
unique.remove("lahore")
print(len(unique))
print(unique)
print("lahore"in unique)
print("faisalabad" in unique)
for city in unique:
    print(city)
a = {1,2,3}
b = {3,4,5}
print(a & b)
print(a | b)
print(a - b)
print (b - a)

