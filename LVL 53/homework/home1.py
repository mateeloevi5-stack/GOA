import time

# 1.
def say_hello(func):
    def wrapper(*args, **kwargs):
        print("ფუნქცია იწყებს მუშაობას...")
        result = func(*args, **kwargs)
        print("ფუნქციამ დაასრულა მუშაობა!")
        return result
    return wrapper

# 2
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print("დრო:", time.time() - start)
        return result
    return wrapper

# 3
def starting_finished(func):
    def wrapper(*args, **kwargs):
        print("Starting...")
        result = func(*args, **kwargs)
        print("Finished!")
        return result
    return wrapper

# 4
def welcome(func):
    def wrapper(*args, **kwargs):
        print("Welcome!")
        return func(*args, **kwargs)
    return wrapper

# 5
def border_decorator(func):
    def wrapper(*args, **kwargs):
        print("--------------------")
        result = func(*args, **kwargs)
        print("--------------------")
        return result
    return wrapper



@say_hello
def test1():
    print("Hello from test 1")

@timer
def test2():
    time.sleep(1)
    print("Hello from test 2")

@starting_finished
def test3():
    print("Hello from test 3")

@welcome
def test4():
    print("Hello from test 4")

@border_decorator
def test5():
    print("Hello from test 5")

test1()
print()
test2()
print()
test3()
print()
test4()
print()
test5()