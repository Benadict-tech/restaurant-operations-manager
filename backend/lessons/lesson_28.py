# ============================================================
# LESSON 28 — CRUD Basics (your first "system design" idea)
# ============================================================
#
# GOAL
#   See that almost every system is built from just FOUR actions.
#   Once you can spot them, designing an app = listing resources
#   (menu items, orders, suppliers) and deciding how the four
#   actions work for each one.
#
# ANALOGY — the stock register notebook at the counter
#   Whatever software we build, the staff only ever do four
#   things with that notebook:
#
#     C - CREATE : write a NEW line     ("add Burger, 250, stock 5")
#     R - READ   : look at the page     ("what's on the menu?")
#     U - UPDATE : edit an OLD line     ("Burger is now 260")
#     D - DELETE : cross a line OUT     ("Shake is off the menu")
#
#   Same four actions, three different tools you've already used:
#
#     | CRUD   | Python (list of dicts) | SQL    | HTTP (our API)      |
#     |--------|----------------------|--------|---------------------|
#     | Create | menu.append(...)     | INSERT | POST   /menu        |
#     | Read   | loop / index         | SELECT | GET    /menu        |
#     | Update | item["price"] = ...  | UPDATE | PUT    /menu/{id}   |
#     |        |                      |        | PATCH  /menu/{id}   |
#     | Delete | menu.remove(...)     | DELETE | DELETE /menu/{id}   |
#
#   Open backend/main.py while reading this — it already has
#   all four operations as real endpoints.
# ============================================================


# ------------------------------------------------------------
# PART 1 — In-memory CRUD (pure Python, no database needed)
# ------------------------------------------------------------
# Same menu dicts you've been using since Phase 1.

menu = [
    {"item_id": 1, "name": "Burger", "price": 250, "stock": 5},
    {"item_id": 2, "name": "Fries",  "price": 120, "stock": 0},
    {"item_id": 3, "name": "Shake",  "price": 180, "stock": 3},
]


# --- C : CREATE ------------------------------------------------
def create_item(name, price, stock):
    """Add a new line to the register. Returns the new item."""
    # id = one more than the biggest id we already have
    new_id = max(item["item_id"] for item in menu) + 1
    item = {"item_id": new_id, "name": name, "price": price, "stock": stock}
    menu.append(item)
    return item


# --- R : READ --------------------------------------------------
def read_items():
    """The whole page. (GET /menu in main.py)"""
    return menu


def read_item(item_id):
    """One line, found by id. (GET /menu/{item_id} in main.py)"""
    for item in menu:
        if item["item_id"] == item_id:   # == compares. = assigns. Don't mix them!
            return item
    return None                          # "not found" — the API turns this into 404


# --- U : UPDATE ------------------------------------------------
# Two flavours exist. Your API has BOTH:
#
#   PUT   = replace the whole line (client must send every field)
#   PATCH = change only the fields sent (patch = small fix)
#
# This one is PATCH-style: pass only what changes.
def update_item(item_id, **changes):
    """Change some fields of one line. Returns updated item or None."""
    item = read_item(item_id)
    if item is None:
        return None
    for key, value in changes.items():
        item[key] = value
    return item

# CALL IT LIKE THIS:        update_item(1, price=260, stock=8)
#   key=value pairs — never pass a bare dict as the last argument.


# --- D : DELETE ------------------------------------------------
def delete_item(item_id):
    """Cross a line out. True if it existed, False if not."""
    item = read_item(item_id)
    if item is None:
        return False
    menu.remove(item)
    return True


# ------------------------------------------------------------
# PART 2 — Predict the output (say it BEFORE you run it)
# ------------------------------------------------------------
# Cover the answers at the bottom of this file.
# For each: write your guess on paper, then run the file.

print(read_item(2))          # PREDICT #1

print(read_item(99))         # PREDICT #2

update_item(1, price=260)
print(read_item(1))          # PREDICT #3 — what changed?

create_item("Pasta", 210, 4)
print(len(menu))             # PREDICT #4

print(delete_item(3))        # PREDICT #5
print(delete_item(3))        # PREDICT #6 — why different from #5?


# ------------------------------------------------------------
# PART 3 — Notice the pattern (this IS the design lesson)
# ------------------------------------------------------------
# Every operation answers the same three questions:
#
#   1. WHICH data?      -> find by item_id (read_item does this)
#   2. WHAT happens?    -> add / look / change / remove
#   3. WHAT if missing? -> return None (later: HTTP 404)
#
# That third question is why your API raises HTTPException(404).
# In memory we return None; over HTTP the status code says it.
#   201 = "I created something"   (your POST uses this)
#   404 = "the line doesn't exist"
#   200 = "here you go"


# ------------------------------------------------------------
# PART 4 — Exercises (write code under each one)
# ------------------------------------------------------------

# EXERCISE 1 — Read with a filter.
#   Write read_menu(max_price) that returns only items whose
#   price is <= max_price. Use a list comprehension or a loop.
#   (In main.py this is the `max_price` query param on GET /menu.)



# EXERCISE 2 — Safe update.
#   update_item(2, colour="red") happily adds a nonsense field.
#   Fix it: only allow keys "name", "price", "stock".
#   Return the item, or None if a bad key was passed.
#   (Your API gets this safety for free from the Pydantic
#   ProductPatch model — same idea, different tool.)



# EXERCISE 3 — Design, don't code.
#   In COMMENTS, write the CRUD set for a new resource:
#   `orders`. For each letter, one line:
#     CREATE -> ...
#     READ   -> ...
#     UPDATE -> ...
#     DELETE -> ...
#   Hint: orders rarely get deleted in real life — what do
#   restaurants do instead? (Think: "cancelled" status.)



# ------------------------------------------------------------
# PART 5 (STRETCH, optional) — same four letters, real MySQL
# ------------------------------------------------------------
# Uncomment only when your local MySQL is running.
# This mirrors lesson_27 and db.py's get_conn().

# import pymysql
#
# conn = pymysql.connect(host="localhost", user="deeps",
#                        password="deeps123", database="deeps_cafe")
# cursor = conn.cursor()
#
# # CREATE
# cursor.execute(
#     "INSERT INTO menu_items (name, price, stock) VALUES (%s, %s, %s)",
#     ("Pasta", 210, 4))
# conn.commit()                        # writes need commit!
#
# # READ
# cursor.execute("SELECT * FROM menu_items WHERE item_id = %s", (2,))
# print(cursor.fetchone())
#
# # UPDATE
# cursor.execute(
#     "UPDATE menu_items SET price = %s WHERE item_id = %s", (260, 1))
# conn.commit()
#
# # DELETE
# cursor.execute("DELETE FROM menu_items WHERE item_id = %s", (3,))
# print(cursor.rowcount)               # 0 = nothing matched = your 404 case
# conn.commit()
#
# cursor.close()
# conn.close()

# Notice: the four letters didn't change. Only the spelling did.
# THAT is why CRUD is the skeleton — the design question is always
# "which resource, which of the four, what if it's missing?"


# ============================================================
# ANSWERS (only look after guessing!)
# ============================================================
# #1 {'item_id': 2, 'name': 'Fries', 'price': 120, 'stock': 0}
# #2 None        (no item has id 99 -> the 404 case)
# #3 {'item_id': 1, 'name': 'Burger', 'price': 260, 'stock': 5}
# #4 4           (create added Pasta -> 4 items)
# #5 True        (Shake existed and was removed)
# #6 False       (already gone — delete is not repeatable)
#
# That last pair is a design rule worth remembering:
# deleting twice must not crash — the second one just says
# "nothing there". Same as GET /menu/99 -> 404.
