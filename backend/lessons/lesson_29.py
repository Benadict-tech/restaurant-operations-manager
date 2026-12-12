# ============================================================
# LESSON 29 — cURL: talk to your API from the terminal
# ============================================================
#
# GOAL
#   curl is a program that sends HTTP requests — the same job
#   your browser does, but typed in a terminal.
#
# ANALOGY
#   The browser is a customer walking into Deeps Cafe.
#   curl is a phone order. The kitchen (FastAPI) cannot tell
#   the difference — a request is a request.
#
# HOW TO USE THIS FILE
#   Every command can be copy-pasted into a real terminal.
#   Running this file just runs them for you and prints results.
#   Needs the API running:
#       cd backend && ../.venv/bin/uvicorn main:app --reload
# ============================================================

import json
import subprocess
import sys

def curl(args):
    """Show the command, run it, show what came back."""
    print(f"\n$ curl {args}")
    out = subprocess.run(f"curl -s {args}", shell=True,
                       capture_output=True, text=True)
    print((out.stdout + out.stderr).strip() or "(no output)")


# --- is OUR kitchen open? --------------------------------------
# A 200 alone is not enough — any app can answer on a port.
# Our GET / returns {"restaurant": "Deeps Cafe", ...}, so we look
# for that name. (Your port 8000 may be busy with another project;
# if so, start uvicorn on a free port: --port 8001)
BASE = None
for port in (8000, 8001, 8080):
    body = subprocess.run(
        f"curl -s --max-time 2 http://localhost:{port}/",
        shell=True, capture_output=True, text=True).stdout
    if "Deeps Cafe" in body:
        BASE = f"http://localhost:{port}"
        break

if BASE is None:
    sys.exit("Couldn't find the Deeps Cafe API on ports 8000/8001/8080.\n"
             "Start it (pick a free port — 8000 may be taken):\n"
             "  cd backend && ../.venv/bin/uvicorn main:app --reload --port 8001")

print(f"(found Deeps Cafe API at {BASE})")


# ------------------------------------------------------------
# PART 1 — Anatomy of a curl command
# ------------------------------------------------------------
#
#   curl -X POST -H "Content-Type: application/json" -d '{...}' URL
#        │        │                                  │        │
#        │        │                                  │        └─ WHERE
#        │        │                                  └─ the BODY (data you send)
#        │        └─ a HEADER: a label on the envelope
#        └─ the METHOD: which CRUD letter this request is
#
#   If you write no -X at all, curl sends GET.
#
#   Options you will use constantly:
#     -X METHOD   set the method: GET POST PUT PATCH DELETE
#     -d '...'    the body (for POST/PUT/PATCH)
#     -H '...'    add a header  (repeatable)
#     -i          show the RESPONSE headers too
#     -v          verbose: show EVERYTHING, request + response
#     -s          silent: no progress meter (this file adds it)
# ============================================================


# ------------------------------------------------------------
# PART 2 — The four CRUD letters as curl commands
# ------------------------------------------------------------

# R — READ (default GET)
curl(f"{BASE}/")

# R — READ with a query string (your GET /menu filters)
curl(f"'{BASE}/menu?category=Beverage'")

# C — CREATE (your POST /menu needs ProductRequest fields:
#           name, price, stock, category, is_available)
created = subprocess.run(
    "curl -s -X POST "
    "-H 'Content-Type: application/json' "
    "-d '{\"name\": \"Curl Cola\", \"price\": 99, \"stock\": 10,"
    "    \"category\": \"Beverage\", \"is_available\": true}' "
    f"{BASE}/menu",
    shell=True, capture_output=True, text=True)
print("\n$ curl -X POST -H 'Content-Type: application/json' "
      "-d '{...Curl Cola...}' " + BASE + "/menu")
print(created.stdout.strip())

# D — DELETE the item we just made (cleans up after itself)
try:
    new_id = json.loads(created.stdout)["added"]["item_id"]
    curl(f"-X DELETE {BASE}/menu/{new_id}")
except (json.JSONDecodeError, KeyError):
    print("\n(POST failed — is MySQL running? Skipping DELETE.)")

# U — UPDATE: PUT replaces the whole item, PATCH edits a few fields.
#     Try this one in YOUR terminal and watch what happens:
#
#   curl -X PATCH -H "Content-Type: application/json" \
#        -d '{"price": 55}' http://localhost:8000/menu/1
#
#   PREDICT #1: it replies {"message": "Changes applied"}.
#   Now run GET /menu/1 — did the price in MySQL actually change?
#   (Peek at main.py line ~77: PATCH still loops over the old
#   in-memory `menu` list — it never touches the database!
#   Success message, zero effect. We'll use this bug in lesson_30.)


# ------------------------------------------------------------
# PART 3 — Headers (the section you asked for)
# ------------------------------------------------------------
#
# A HEADER is a labelled line on the envelope — not the letter
# inside. Format:   Name: value
#
#   REQUEST headers (you → kitchen):
#     Host             which site you're calling
#     Content-Type     "the body I'm sending is JSON"
#     Accept           "please send JSON back"
#     Authorization    "here is my ID badge"     (Phase 5: JWT)
#     Cookie           "here is my session_id"   (Part 4 below)
#     User-Agent       who is calling (e.g. curl/8.x)
#
#   RESPONSE headers (kitchen → you):
#     Content-Type     what the body actually is
#     Content-Length   how many bytes the body is
#     Set-Cookie       "take this ID, show it next time"
#
# HOW TO SEE THEM:
#   curl -i  URL   -> response headers printed above the body
#   curl -v  URL   -> BOTH directions; lines starting > are what
#                     curl sent, < are what the server sent back

curl(f"-i {BASE}/")          # PREDICT #2: which header names appear?

# (Run `curl -v {BASE}/about` in your terminal — verbose is loud,
#  that's the point. Count the > lines: that's a full request.)


# ------------------------------------------------------------
# PART 4 — What session_id does
# ------------------------------------------------------------
#
# HTTP is STATELESS: every request arrives as a total stranger.
# The server remembers nothing between requests.
#
# So after you log in, the server hands you a token:
#
#     Server -> you:   Set-Cookie: session_id=a9f3k2
#     you -> Server:   Cookie: session_id=a9f3k2     (every request after)
#     Server thinks:   "a9f3k2... ah, that's Benadict, the manager."
#
# ANALOGY — the order-token stub:
#   You pay at the counter and get stub #42. The stub isn't food
#   and proves nothing on its own — but when you show it, staff
#   know which order is yours. session_id is that stub.
#
# curl can save and resend cookies like a browser:
#
#   curl -c jar.txt -X POST -d '...' URL   # -c: save Set-Cookie to file
#   curl -b jar.txt URL                    # -b: send saved cookies back
#
# Our API has NO login yet — Phase 5 adds it, using
#   Authorization: Bearer <token>   instead of a cookie.
# Same idea, different header. You'll learn why in Phase 7 lesson 23.


# ------------------------------------------------------------
# PART 5 — Predict & exercises
# ------------------------------------------------------------

# PREDICT #3: what status code does this print, and why?
curl(f"-i {BASE}/menu/999")

# PREDICT #4: curl with NO -X and NO -d sends which method?

# EXERCISE 1 — write the curl command (don't run it):
#   GET /menu, but only items in category "Beverage".



# EXERCISE 2 — write the curl command:
#   POST a new item: Masala Dosa, price 150, stock 12,
#   category "Breakfast", available.
#   Then write the DELETE command to remove it by its new id.



# EXERCISE 3 — terminal work:
#   Run:  curl -v http://localhost:8000/about
#   List which printed lines were sent BY you (>) and which
#   came back (<). Find Content-Type on both sides.



# EXERCISE 4 — bridge to the browser:
#   Open DevTools -> Network -> click one request.
#   Find the same headers you just used: Content-Type, Accept,
#   User-Agent. Same HTTP, different envelope. (Phase 7 Part C
#   goes deep on this.)


# ============================================================
# ANSWERS (only look after guessing!)
# ============================================================
# #1  The PATCH says "Changes applied" but MySQL is untouched —
#     it edited the old in-memory list, not the database.
# #2  content-type: application/json, content-length, date,
#     server — the -i flag shows them above the JSON body.
# #3  404 — /menu/{item_id} raises HTTPException(404) when the
#     row doesn't exist; the status line reads "404 Not Found".
# #4  GET — it's the default when there's no body to send.
