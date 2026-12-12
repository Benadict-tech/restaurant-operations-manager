from contextlib import contextmanager
import time

# @contextmanager
# def kitchen_shift(name):
#     print(f"{name} clocks in")
#     yield name                          # the 'as' value
#     print(f"{name} clocks out")         # runs even on exception

# with kitchen_shift("Ravi") as cook:
#     print(f"{cook} is cooking")
#     raise ValueError("burned the sauce")   # crash mid-shift...

# # → Ravi clocks in / Ravi is cooking / Ravi clocks out / THEN the traceback

# @contextmanager
# def transaction(val):
#     print("BEGIN")
#     print(val)
#     try:
#         yield
#         print("COMMIT")           # only reached if block succeeded
#     except:
#         print("ROLLBACK")         # block raised → undo
#         raise


# with transaction(2) as file:
#     print(file)

@contextmanager
def order_session():
    print("order session opened")
    try:
        yield
    finally:
        print("order session closed")

with order_session() as f :
    raise ValueError
    print(f)

# @contextmanager
# def timer_block(label):
#     start_time = time.time()
#     yield
#     elapsed = time.time() - start_time
#     print(f"{label} took {elapsed:.2f}s") 

# with timer_block("Hi"):
#     time.sleep(0.3)


