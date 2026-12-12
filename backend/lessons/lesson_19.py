import time

# def combine_bill(*amounts) -> float:
#     return sum(amounts)

# print(combine_bill(78,12,67))
# print(combine_bill(5))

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
def describe_order(item: str, **options) -> str:
    details = ", ".join(f"{k}={v}" for k, v in options.items())
    print(f"{item} ({details})")


describe_order("Burger", qty=2, spice="hot")


# def discount(price: float,percent: float) -> float:
#     print(f"{price} : {percent}")

# discount("Bur","2")