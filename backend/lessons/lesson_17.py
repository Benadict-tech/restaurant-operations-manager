import time
from functools import wraps

def log_calls(func):
    
    def wrapper(*args, **kwargs):
        print(f"→ calling {func.__name__}")
        result = func(*args, **kwargs)      # run the real function
        print(f"← {func.__name__} done")
        return result                        # pass its result back
    return wrapper                          # return the REPLACEMENT

# @log_calls
# def place_order(item, qty):
#     return f"{qty}x {item}"

# # is EXACTLY the same as writing:
# place_order = log_calls(place_order)

# print(place_order)

# @log_calls
# def greet():
#     print("hello")
 
# greet()



def timer(func):
    
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} took {elapsed:.2f}s")
        print(func.__name__)
        return result
    return wrapper

@timer
@log_calls
def prep_order(item):
    time.sleep(2)
    return f"{item} ready"

burger = prep_order("Burger")
print(burger)
pizza = prep_order("Pizza")
print(pizza)