data = {
    "city": "Islamabad",
    "temp": {"min": 8, "max": 21},
    "days": ["Mon", "Tue", "Wed"],
    "people": [
        {"name": "Ali", "age": 20},
        {"name": "Sara", "age": 19},
    ],
}
print(data.get("country", "pakistan"))  

print(data["city"]) 
print(data["people"][0])    
print(data["people"][0]["name"])  
print(data["days"])
print(data["temp"] )   

for person in data["people"]:
    print("NAME:", person["name"], ":", "AGE:",  person["age"])

print(data)