class Student:
    def __init__(self, name, age):
        self.anme = name 
        self.age= age
    def __add__(self, other):
        return self.age + other.age 
p1= Student("Amit", 22)
p2= Student("Sachin", 19)

print(p1+p2)