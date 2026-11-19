def simple_decorator(func):
    def wrapper(name):
        print("Before the function call")
        #Call the original funtion and store the result
        say = func(name)
        print("After the function call")
        # return the result
        return say
    return wrapper

@simple_decorator
def say_hello(name):
    print("function being executed")
    return name

#call the decorated functions
print(say_hello('Rohit'))

# Before the function call
# function being executed
# After the function call
# Rohit