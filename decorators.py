def deco_example(func):
    def wrapper():
        print("before")
        func()
        print("after")
    return wrapper

@deco_example
def greet():
    print("hello")
greet()