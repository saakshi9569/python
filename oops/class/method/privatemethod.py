# Name Mangling in Python using a private method
class Calculator:
    def __init__(self):
        self.result=0

    def __validate(self,num):
        if not isinstance(num, (int,float)):
            return False
        return True
    def add(self, num):
        if self.__validate(num):
            self.result +=num
        else:
            print("Invalid number")
calc=Calculator()
calc.add(10)
calc.add(5)
print(calc.result) # o/p-> 15
#calc.__validate(5) # This would cause an error

# Syntax	Meaning
# name	    Public attribute/method
# _name	    Protected-style convention
# __name	Private-style name mangling
# __name__	Special / Magic method