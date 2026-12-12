# ============================================================
# LESSON 30 — Basics of System Design
# ============================================================
#
# GOAL
#   "System design" sounds big. At your level it means one thing:
#   choosing the PARTS of your app and how they talk to each
#   other. You already own all three parts:
#
#      browser / curl / React ──HTTP──> FastAPI ──SQL──> MySQL
#            CLIENT                   SERVER             DATABASE
#         "asks for things"      "applies the rules"   "remembers things"
#
# ANALOGY — the cafe itself
#   Customer ──order──> waiter ──writes in──> stock register.
#   The customer never touches the register; the waiter never
#   decides prices. Each part has ONE job. That is design rule #1.
# ============================================================


# ------------------------------------------------------------
# PART 1 — The journey of ONE request
# ------------------------------------------------------------
# Trace `curl http://localhost:8000/menu` like a parcel:
#
#   1. curl builds an HTTP request: "GET /menu HTTP/1.1"
#      + headers (Host, Accept, User-Agent...)
#   2. It travels over the network to localhost:8000.
#   3. FastAPI matches the path+method -> menu_list() runs.
#   4. menu_list() opens a MySQL connection, sends SELECT.
#   5. MySQL finds the rows, sends them back.
#   6. FastAPI turns rows into JSON, attaches a status code.
#   7. The response travels back; curl prints it.
#
# Every request you have ever made — browser, React, curl,
# mobile app — takes this same walk. Design = deciding WHO
# does each step.
#
# PREDICT #1: for POST /order, which steps change? Which stay
# the same? (Hint: only steps 3-5 differ — new route, new SQL.)


# ------------------------------------------------------------
# PART 2 — Three rules you can use TODAY
# ------------------------------------------------------------
#
# RULE 1 — ONE SOURCE OF TRUTH.
#   One piece of data should live in ONE place.
#   Your main.py is breaking this rule right now:
#     - POST /menu and DELETE /menu use MySQL
#     - PATCH /menu and POST /order still use the old `menu` list
#   Two "menus" exist -> they can disagree -> the PATCH endpoint
#   says "Changes applied" while MySQL never changes (lesson_29!).
#   Fixing this IS Phase 4 lesson 10: one truth = the database.
#
# RULE 2 — EACH PART DOES ONE JOB.
#   Today main.py does everything: routing, rules, SQL strings.
#   Phase 5 splits it into layers:
#       router      -> "which function answers this URL?"
#       service     -> "what are the business rules?" (no HTTP)
#       repository  -> "how do I talk to the database?" (no routes)
#   Waiter analogy again: waiter, manager, ledger — not one
#   person doing all three.
#
# RULE 3 — DESIGN THE UNHAPPY PATH TOO.
#   "What if the item doesn't exist?"  -> 404
#   "What if stock runs out?"          -> 409 (ItemOutOfStock)
#   "What if MySQL is down?"           -> 500 + clean error
#   A design that only works when nothing goes wrong isn't a
#   design. Your HTTPException raises ARE design decisions.


# ------------------------------------------------------------
# PART 3 — Stateless: why session_id exists (lesson_29 link)
# ------------------------------------------------------------
# The server treats every request as a stranger. That is a
# DESIGN CHOICE called "stateless" — it makes servers simple
# and lets any of 1000 servers answer your next request.
# The cost: the client must re-introduce itself every time,
# with a session_id cookie or an Authorization: Bearer token.
# State lives in the DATABASE — that's its one job — not in
# the server's memory. (Rule 1 again: server's `menu` list was
# a second, forbidden, source of truth.)


# ------------------------------------------------------------
# PART 4 — A system in 30 lines (run this file)
# ------------------------------------------------------------
# Same three actors, shrunk to functions. Watch the hops.

DB = {"Burger": {"price": 250, "stock": 5},
      "Fries":  {"price": 120, "stock": 0}}

def client(name):
    """The customer. Only knows how to ASK."""
    print(f"  client  -> GET /menu/{name}")
    answer = server_get_menu_item(name)
    print(f"  client  <- {answer}")
    return answer

def server_get_menu_item(name):
    """The waiter. Checks rules, never stores data."""
    print(f"  server  -> SELECT for '{name}'")
    row = db_select(name)
    if row is None:
        print("  server  <- 404 (not on the menu)")
        return {"status": 404}
    print("  server  <- 200 + row")
    return {"status": 200, "item": row}

def db_select(name):
    """The register. Remembers, never decides."""
    print(f"  db      -> found? {name in DB}")
    return DB.get(name)

client("Burger")
client("Shake")          # PREDICT #2: which prints differ?


# ------------------------------------------------------------
# PART 5 — Exercises
# ------------------------------------------------------------

# EXERCISE 1 — Trace it yourself.
#   In comments, write the 7-step journey of:
#       POST /order  {"product_name": "Burger", "quantity": 2}
#   (Follow the arrows in Part 1. Include the 409 case.)



# EXERCISE 2 — Find the rule-1 violations.
#   Open backend/main.py. List every endpoint that still reads
#   or writes the in-memory `menu` list instead of MySQL.
#   These are the bugs "wire real DB into FastAPI" will fix.



# EXERCISE 3 — Design on paper.
#   A new resource arrives: `suppliers` (name, contact).
#   Write its CRUD set — one line each, like lesson_28:
#     CREATE -> ...
#     READ   -> ...
#     UPDATE -> ...
#     DELETE -> ...
#   Then: which of the three parts changes? (Answer: all of
#   them, a little — new route, new SQL, new table.)



# EXERCISE 4 — The big question.
#   The cafe opens a SECOND branch with its own register.
#   Which rule breaks immediately? What single change keeps
#   both branches selling from the same stock count?
#   (This is why databases exist.)


# ============================================================
# ANSWERS (only look after guessing!)
# ============================================================
# #1 Steps 1-2 and 6-7 are identical for every request — build
#    envelope, travel, status, print. Only 3-5 change: a
#    different route runs, different SQL executes.
# #2 "found? False", then server replies 404 — same hops,
#    different ending. Even a missing item completes the journey.
# #4 Rule 1 — two registers = two truths = customers see
#    different menus. Fix: BOTH branches share ONE register
#    (one database); the waiters stay separate.
