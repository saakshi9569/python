class Student:
    def __init__(self,name,age):
        self.name= name
        self.age= age
p1=Student("Lalu", 75)
p2=Student("Lalu", 75)

print(p1==p2) #gives false