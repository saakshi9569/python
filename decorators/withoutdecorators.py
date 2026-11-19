def make_pretty(func):
    def inner():
        print("I got decorated")
        func()
    return inner

def ordinary():
    print("I am ordinary")

newfunc= make_pretty(ordinary)
newfunc()

# I got decorated
# I am ordinary