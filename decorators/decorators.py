def changecase(func):
    def myinner(x):
        return func(x).upper()
    return myinner

@changecase
def my_function(name):
    return "Hello " + name

print(my_function("lalu"))
print(my_function("rabri"))

# HELLO LALU
# HELLO RABRI