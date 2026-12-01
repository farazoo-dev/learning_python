colors =[ "red" , "blue", "green"]

print (colors [0])
print (colors [1])
print (colors [2])
print (colors [-1])
print (len(colors))

colors.append("yellow")
colors.remove("green")

for color in colors:
      print("i like ", color)


marks = [40,75,82,90,88]

for mark in marks:
    print("student marks:" , mark)

print ("First student Marks are:" , marks [0])
print ("First student Marks are:" , marks [-5])
print ("Fifth student Marks are:" , marks [-1])
print (("total students:") , len(marks))
marks.append(95)
for mark in marks:
    print("student marks:" , mark)
marks.remove(75)
for mark in marks:
    print("student marks:" , mark)

print ("THE SUM OF THE LIST IS:",   sum(marks))
print ("THE MAXIMUM OF THE LIST IS:",   max(marks))

numbers = [1,2,3,4,5]
total = 0
for number in numbers:
     total += number
     print("the sum of the numbers are :", total)