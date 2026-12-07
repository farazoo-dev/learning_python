import json
names =["ali", "faraz", "usman"]

with open ("names.json", "w") as file:
    json.dump(names, file)

with open ("names.json", "r") as file:
    names = json.load(file)
    

for name in names:
      print (name)