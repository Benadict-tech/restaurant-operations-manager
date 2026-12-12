# ============================================================
# LESSON 33 — Payment Gateways: never count the cash yourself
# ============================================================
#
# GOAL
#   A payment gateway (Stripe, Razorpay) collects card details
#   FOR you. Your server never sees a card number — it only
#   sees a signed receipt saying "paid".
#
# RULE #1: NEVER let card numbers touch your server.
#   Storing them means audits, breaches, lawyers. The gateway
#   wears the armour; you just read the receipt.
#
# ANALOGY — the bank at the counter
#   Customer wants to pay. You don't count their cash — the
#   bank does, then hands YOU a sealed receipt. You only trust
#   receipts carrying the bank's seal. A receipt the customer
#   "printed at home" proves nothing.
# ============================================================


# ------------------------------------------------------------
# PART 1 — The five-step flow (memorise this shape)
# ------------------------------------------------------------
#
#   1. ORDER      client -> your server: "pay ₹500 for order #5"
#   2. CREATE     your server -> gateway: creates a payment order,
#                 gets back  order_id = "pay_abc123"
#   3. PAY        client pays on the GATEWAY's checkout page
#                 (their page, their security — not yours)
#   4. WEBHOOK    gateway -> YOUR server: "pay_abc123 succeeded"
#                 — the twist: the gateway calls your API!
#   5. FULFIL     you verify the signature, THEN mark order paid,
#                 THEN reduce stock / confirm the order
#
# THE BIG MISTAKE to avoid: trusting the CLIENT.
#   The browser will happily tell you "payment done!" — that's
#   the customer printing their own receipt. The ONLY truth is
#   the webhook + its signature. (Rule from lesson_30: the
#   client is never a source of truth.)


# ------------------------------------------------------------
# PART 2 — Keys and signatures (this all runs)
# ------------------------------------------------------------
# Two keys, different jobs:
#   PUBLISHABLE key -> in the frontend, opens the checkout.
#                      Safe to show — it can only START a payment.
#   SECRET key      -> on the server only. Creates orders and
#                      reads webhooks. os.environ, never in code.
#
# SIGNATURE: the gateway signs each webhook with YOUR secret
# using HMAC — a math recipe:
#       signature = HMAC(secret_key, the_webhook_body)
#   You recompute it on your side. Match? Really from the bank.
#   No match? Forged receipt — reject.

import hmac, hashlib

WEBHOOK_SECRET = "whsec_learning_demo"   # pretend this came from os.environ

def gateway_sign(body: bytes) -> str:
    """What the gateway does before POSTing to your webhook."""
    return hmac.new(WEBHOOK_SECRET.encode(), body,
                    hashlib.sha256).hexdigest()

def webhook_is_legit(body: bytes, signature: str) -> bool:
    """What YOUR endpoint does. compare_digest = safe comparison
       (== can leak hints through timing; don't use it on secrets)."""
    expected = gateway_sign(body)
    return hmac.compare_digest(expected, signature)


# --- a fake webhook arrives --------------------------------------
body = b'{"payment_id": "pay_abc123", "order_id": 5, "status": "paid"}'
good_sig = gateway_sign(body)                          # from the "gateway"
bad_sig  = "9" * 64                                    # customer's forgery

print(webhook_is_legit(body, good_sig))    # PREDICT #1
print(webhook_is_legit(body, bad_sig))     # PREDICT #2

# Sneaky case: the attacker keeps the signature but edits the body.
tampered = body.replace(b'"paid"', b'"paidx"')
print(webhook_is_legit(tampered, good_sig))  # PREDICT #3 — why?


# ------------------------------------------------------------
# PART 3 — The webhook arrives TWICE (idempotency)
# ------------------------------------------------------------
# Networks retry. Gateways resend. Your webhook endpoint WILL
# get the same "paid" message more than once.
# Design for it: remember processed payment_ids; if seen, just
# say "thanks, already done" — NEVER fulfil an order twice.
# Same rule as lesson_28: doing it twice must be harmless.

processed = set()

def handle_webhook(payment_id, order_id):
    if payment_id in processed:
        print(f"  webhook: {payment_id} seen before — ignore")
        return
    processed.add(payment_id)
    print(f"  webhook: {payment_id} PAID -> fulfil order {order_id}")

handle_webhook("pay_abc123", 5)
handle_webhook("pay_abc123", 5)    # the retry — PREDICT #4


# ------------------------------------------------------------
# PART 4 — What the endpoints look like (sketch for main.py)
# ------------------------------------------------------------
#   POST /payments/create   body: {"order_id": 5, "amount": 500}
#       -> call gateway SDK with SECRET key -> create order
#       -> return {"payment_order_id": "pay_abc"} to the client
#
#   POST /webhooks/payment
#       -> read RAW body bytes (needed for signature check)
#       -> read the signature header the gateway sends
#       -> webhook_is_legit()? fulfil order : raise 400
#
# Real-world pieces when you're ready:
#   Razorpay (₹, India) or Stripe — both have "test mode" with
#   fake cards (Stripe: 4242 4242 4242 4242) so you can build
#   the whole flow without real money.
#   Docs search: "razorpay python sdk orders" / "stripe payment
#   intent webhook". The five steps above are identical in both.


# ------------------------------------------------------------
# PART 5 — Exercises
# ------------------------------------------------------------

# EXERCISE 1 — spot the flaw.
#   A junior dev writes: POST /orders/5/paid { "paid": true }
#   and marks the order paid from the request body.
#   In comments, list TWO reasons this is broken. (Hint: who
#   is the source of truth? what can a curl command do?)


# EXERCISE 2 — fulfil safely.
#   Extend handle_webhook: fulfilment should ALSO check the
#   order isn't already fulfilled. Where does that state
#   belong — a Python set, or the database? Why?


# EXERCISE 3 — map it to CRUD.
#   Which CRUD letter is a webhook for YOUR system? Which
#   letter does the gateway perform on ITS side? (lesson_28
#   thinking: same four letters, different owners.)


# ============================================================
# ANSWERS
# ============================================================
# #1  True   — signature matches: really the gateway talking.
# #2  False  — wrong signature: forged receipt, reject.
# #3  False  — the signature was computed over the ORIGINAL
#     body; change one byte and it no longer matches. This is
#     exactly why HMAC exists.
# #4  "seen before — ignore" — the same payment fulfilled once.
#     Idempotent = repeating the request changes nothing.
