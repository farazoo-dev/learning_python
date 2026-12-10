number = [2,3,4,5,6]
evens = [n for n in number if n % 2 == 0]
doubled = [n * 2 for n in number]
print(doubled)
print(evens)

names =["faraz", "ali", "sara"  ]
big_names = [name.title() for name in names ]
print(sorted(big_names))

marks = [40,50,60,70,90]
print(sorted(marks))
marks.sort()
print(marks)
print(sorted(marks, reverse = True))
#usinglist through function and key

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

def get_average(s):
    return s.average()

students = [
    Student("Ali", [80, 70, 90]),
    Student("Sara", [50, 60, 55]),
    Student("Usman", [95, 90, 85]),
]

top_first = sorted(students, key=get_average, reverse=True)

for s in top_first:
    print( "NAME:",  s.name, "\n",    "MARKS:",  s.marks, "\n",    "AVERAGE:",  s.average(), "\n",  "\n")

expenses = [
    {"item": "Food", "amount": 500,},
    {"item": "Bus", "amount": 150, },
    {"item": "Books", "amount": 1200, },
]

biggest_first = sorted(expenses, key=lambda e: e["amount"], reverse=True)
for expense in biggest_first:
    print(expense)
    print()
items = ["pen", "book", "bag"]

items.remove("book")   
items.pop(0)           
print(items)