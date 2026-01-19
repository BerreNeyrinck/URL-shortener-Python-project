# Python code to illustrate 
# Decorators with parameters in Python 
def call_n_m_times(x,y):
    print("Inside decorator 1")
    
    def inner(func):
        def wrapper(*args, **kwargs):
            for _ in range(0, x**y):
                func()
                print(func.__name__)
                print(*args, **kwargs)
        return wrapper
    return inner

def call_tester(y):
    print("Inside decorator 2")
    
    def inner(func):
        def wrapper(*args, **kwargs):
                func()
                print(func.__name__)
                print(*args, **kwargs)
                print(f"call tester {y}")
        return wrapper
    return inner


@call_n_m_times(1,1)
@call_tester(1)
def Hello(*args, **kwargs):
    print("Hello Decorator!")

# Call the decorated function
Hello(1,2,3)


