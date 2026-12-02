class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __lt__(self, other):
        return self.age < other.age

p1= Student("amit", 22)
p2 = Student("sachin", 19)

print(p1 < p2)