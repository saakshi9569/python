class Student:
    def __init__(self,name,age):
          self.name=name
          self.__age=age
p1=Student("amit",40)

#This is how Python mangles the name:
print(p1._Student__age) #not recommended!  #o/p-> 40
# print(p1.__age)#error



# 40
# Traceback (most recent call last):
#   File "/home/sakshi/Documents/github/python/oops/class/mangling/mangling.py", line 9, in <module>
#     print(p1.__age)#error
#           ^^^^^^^^
# AttributeError: 'Student' object has no attribute '__age'



# Variable	  Meaning	                Accessibility
# name	      Public	                Direct access
# age	      Protected convention	    Direct access possible
# age	      Name-mangled	            Access through mangled name possible

