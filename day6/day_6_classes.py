class Cat:
    pass

cat1 = Cat()
cat2 = Cat()

cat1.name = "bella"
cat2.name = "rexx\n"

print(cat1.name)
print(cat2.name)

class Dog:
    def __init__(self, name):
     self.name = name

dog1 = Dog("billa")
dog2 =Dog("billi")
print(dog1.name)
print(dog2.name, "\n") 

class Bird:
    def __init__(self, name, age):
        self.name = name
        self.age = age
bird1 = Bird("tweety", 3)
bird2 = Bird("quacky", 1)

print("bird name:", bird1.name,"\n" "bird age:", bird1.age)
print("bird name:", bird2.name,"\n" "bird age:", bird2.age)

class Bird:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def speak(self):
        print(self.name, "says: tweet")
    def birthday(self):
        self.age += 1
        print(self.name, "is now", self.age)
    def is_old(self):
        return self.age > 5
bird1 = Bird("Quacky", 5)
bird2 = Bird("Tweety", 1)
bird1.speak()
bird2.speak()
bird1.birthday()
bird2.birthday()
bird1.is_old()   

class Student:
    def __init__(self, name, age, ):
        self.name = name
        self.age = age
    def show(self):
        print("Name:", self.name)
        print("Age:", self.age)
    def birthday(self):
        self.age += 1
        print(s1.name, "is now", self.age)
s1 = Student("ali", 5)
s2 = Student("usman", 6)
s3 = Student("lala", 7)
students = [s1, s2, s3]

number = 1
for s in students:
    print("Student", number)
    s.show()
    number += 1
s1.birthday()


