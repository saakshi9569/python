# Protected Attributes in Python using a single underscore (_).
class Student:
    def __init__(self, name, salary):
        self.name= name
        self._salary= salary #protected property
p1=Student("Lalu",101)
print(p1.name) #o/p-> Lalu
print(p1._salary) #o/p-> 101  #can access