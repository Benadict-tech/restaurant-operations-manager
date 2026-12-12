# ============================================================
# LESSON 31 — Middleware: the door-check EVERY request passes
# ============================================================
#
# GOAL
#   Middleware is code that runs for EVERY request — once on
#   the way IN (before your route) and once on the way OUT
#   (after your route replies).
#
# ANALOGY — the security guard at the cafe door
#   In : checks each customer (allowed in? count them, log time)
#   Out: stamps the receipt on the way out
#   The chef (your route function) never sees the guard —
#   but every customer passed him.
#
# WHY IT EXISTS
#   Some jobs belong to EVERY endpoint, not one:
#     - log every request
#     - time every request
#     - block strangers (auth! your Phase 5 JWT check lives here)
#     - add the same header to every response
#   Writing that inside each route = copy-paste madness.
#   Middleware = write it once, apply to all.
# ============================================================


# ------------------------------------------------------------
# PART 1 — The idea, in plain Python (no FastAPI yet)
# ------------------------------------------------------------
# Middleware is just a function that WRAPS another function.
# You know this shape already — Phase 2 lesson 6, decorators.

def chef():                       # the route: does the real work
    return "burger ready"

def guard(job):                   # the middleware: wraps the chef
    def wrapper():
        print("  guard: customer walking IN")     # before
        result = job()                            # let them through
        print("  guard: stamping receipt OUT")    # after
        return result + " [checked]"
    return wrapper

guarded_chef = guard(chef)
print(guarded_chef())   # PREDICT #1: what 3 lines print?


# ------------------------------------------------------------
# PART 2 — Real FastAPI middleware (this runs!)
# ------------------------------------------------------------
import warnings
warnings.filterwarnings("ignore", message=".*httpx.*starlette.*")  # TestClient deprecation chatter

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
import time

app = FastAPI()


# The ONE line to remember:  response = await call_next(request)
#   before call_next  -> the IN direction  (request arriving)
#   after call_next   -> the OUT direction (response leaving)

@app.middleware("http")
async def timer_and_logger(request: Request, call_next):
    # --- IN: runs BEFORE the route ---
    start = time.time()
    print(f"  mw IN : {request.method} {request.url.path}")

    response = await call_next(request)   # hand it to the route

    # --- OUT: runs AFTER the route answered ---
    took = (time.time() - start) * 1000
    response.headers["X-Took-Ms"] = f"{took:.1f}"
    print(f"  mw OUT: replied in {took:.1f}ms")
    return response


# Middleware can also BLOCK: don't call call_next at all.
# Here: protect POST /menu — no secret stamp on the envelope,
# the guard turns you away before the chef ever cooks.
@app.middleware("http")
async def kitchen_key(request: Request, call_next):
    if request.method == "POST" and request.url.path == "/menu":
        if request.headers.get("X-Staff-Key") != "deeps123":
            return JSONResponse({"detail": "staff only"}, status_code=401)
    return await call_next(request)


@app.get("/menu")
def menu():
    return {"menu": ["Burger", "Pizza"]}

@app.post("/menu", status_code=201)
def add():
    return {"added": True}


# TestClient = a fake customer that lives inside this file.
# No uvicorn needed.
client = TestClient(app)

print("\nGET /menu — should pass the guard:")
r = client.get("/menu")
print(" ", r.status_code, r.json(), "| X-Took-Ms:", r.headers["x-took-ms"])

print("\nPOST /menu without the key — PREDICT #2:")
r = client.post("/menu")
print(" ", r.status_code, r.json())

print("\nPOST /menu WITH the key:")
r = client.post("/menu", headers={"X-Staff-Key": "deeps123"})
print(" ", r.status_code, r.json())


# ------------------------------------------------------------
# PART 3 — Connect to your real main.py
# ------------------------------------------------------------
# Copy the pattern into backend/main.py when ready:
#
#     app = FastAPI()
#
#     @app.middleware("http")
#     async def log_requests(request: Request, call_next):
#         print(f"{request.method} {request.url.path}")
#         return await call_next(request)
#
# Then run uvicorn and hit it with curl (lesson_29!) — watch the
# terminal print once per request, whatever the URL.
#
# TWO middlewares you'll meet soon:
#   CORSMiddleware — lets the React app call your API from a
#                    different port (Phase 7 lesson 17)
#   Auth middleware — checks the JWT badge on every request
#                    before routes run (Phase 5)
#
# ORDER MATTERS: middlewares wrap like onion layers. The last
# one registered is the OUTERMOST — it sees the request first.


# ------------------------------------------------------------
# PART 4 — Exercises
# ------------------------------------------------------------

# EXERCISE 1 — request counter.
#   Write middleware that counts requests in a global variable
#   and prints "request #N". Run client.get("/menu") 3 times.
#   Careful: the counter must live OUTSIDE the function —
#   same rule as 'variables used before assignment'.


# EXERCISE 2 — the stamp.
#   Add a header "X-Restaurant: Deeps-Cafe" to every response
#   (you already have the pattern — X-Took-Ms above).


# EXERCISE 3 — block by path.
#   Extend kitchen_key so DELETE /menu/{id} also needs the
#   staff key. Test it: client.delete("/menu/1") with and
#   without the header. This IS how Phase 5 role-checks work.


# ============================================================
# ANSWERS
# ============================================================
# #1  guard: customer walking IN
#     guard: stamping receipt OUT
#     burger ready [checked]
# #2  401 {"detail": "staff only"} — the route never ran.
#     That's the whole point of middleware: some requests
#     die at the door.
