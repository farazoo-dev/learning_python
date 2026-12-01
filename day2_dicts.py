student = {"name": "Faraz", "age": 20, "city": "Islamabad"}

print(student["name"])      
student["age"] = 21         
student["grade"] = "A"      

for key, value in student.items():
    print(key, ":", value)