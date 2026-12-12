# ============================================================
# LESSON 32 — OTP & Email: prove it's really them
# ============================================================
#
# GOAL
#   An OTP (one-time password) is a short code the server makes,
#   sends to the user's email/phone, and checks when typed back.
#   It proves: "this person owns that email address."
#
# ANALOGY — the phone-ahead table booking
#   Customer calls to book a table. Cafe calls THEM BACK on the
#   number they gave. If a real human answers — it's their number.
#   The OTP is that callback, turned into 6 digits.
#
# THE FOUR STEPS (all OTP systems are these, nothing more):
#   1. GENERATE  a random code            ("483920")
#   2. STORE     code + email + expiry    (server remembers it)
#   3. SEND      the code to the email    (SMTP / email service)
#   4. VERIFY    compare what user typed  (right? expired?)
# ============================================================

import os
import random
import time


# ------------------------------------------------------------
# PART 1 — Generate + store (this all runs, no email needed)
# ------------------------------------------------------------

def generate_otp():
    """6-digit code. random is fine for learning;
       real systems prefer the `secrets` module (harder to guess)."""
    return f"{random.randint(0, 999999):06d}"


# The "OTP table" — in production this is a DB table or Redis,
# not a dict. Same columns though.
#   email -> (code, expires_at)
otp_store = {}

OTP_VALID_SECONDS = 300   # 5 minutes — then the code dies

def send_otp(email):
    code = generate_otp()
    otp_store[email] = (code, time.time() + OTP_VALID_SECONDS)
    # For the lesson we PRINT instead of emailing.
    # Part 3 shows the real send — the only line that changes.
    print(f"  [pretend email to {email}]  Your OTP: {code}")

def verify_otp(email, typed):
    """Three checks, in order: exists? expired? matches?"""
    stored = otp_store.get(email)
    if stored is None:
        return "no OTP was sent to this email"
    code, expires_at = stored
    if time.time() > expires_at:
        return "expired — ask for a new one"
    if typed != code:
        return "wrong code"
    del otp_store[email]          # one-time means ONE time
    return "verified"


# --- play it out -------------------------------------------------
send_otp("chef@deeps.cafe")
real_code = otp_store["chef@deeps.cafe"][0]   # peek at our own memory

print(verify_otp("nobody@deeps.cafe", "000000"))   # PREDICT #1
print(verify_otp("chef@deeps.cafe", "111111"))     # PREDICT #2
print(verify_otp("chef@deeps.cafe", real_code))    # PREDICT #3
print(verify_otp("chef@deeps.cafe", real_code))    # PREDICT #4 — why different?


# ------------------------------------------------------------
# PART 2 — Design notes that matter
# ------------------------------------------------------------
# - EXPIRY: a code that lives forever can be guessed forever.
#   time.time() is seconds since 1970; +300 = "valid 5 min".
#
# - ONE-TIME: delete after success, or attackers replay it.
#   (PREDICT #4 above shows why.)
#
# - ATTEMPT LIMIT: after ~5 wrong guesses, delete the code too.
#   Otherwise someone tries all 1,000,000 combinations.
#   (That's EXERCISE 2.)
#
# - NEVER hardcode secrets — not even in a lesson repo.
#   Passwords/keys come from environment variables:
#       os.environ["EMAIL_PASSWORD"]
#   and from a .env file that's gitignored. lesson_27's inline
#   DB password is fine for local play, but it's the habit to
#   unlearn before anything real.


# ------------------------------------------------------------
# PART 3 — Actually sending the email (SMTP)
# ------------------------------------------------------------
# SMTP = the postal service of the internet. Python's smtplib
# is the postman; Gmail is the post office. To use Gmail you
# need an "app password" (a special password just for programs):
#   myaccount.google.com -> Security -> App passwords
#
# This is REAL working code — uncomment, set the two env vars,
# and it sends. Keep it commented until then.

# import smtplib
# from email.mime.text import MIMEText
#
# def email_otp(to_email, code):
#     sender = os.environ["CAFE_EMAIL"]
#     password = os.environ["CAFE_EMAIL_PASSWORD"]   # app password!
#
#     msg = MIMEText(f"Your Deeps Cafe OTP: {code} (valid 5 min)")
#     msg["Subject"] = "Your login code"
#     msg["From"] = sender
#     msg["To"] = to_email
#
#     with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
#         server.login(sender, password)
#         server.send_message(msg)
#
# Then inside send_otp(), replace the print with:
#     email_otp(email, code)
#
# Set the env vars in your terminal first (never in the file):
#   export CAFE_EMAIL="you@gmail.com"
#   export CAFE_EMAIL_PASSWORD="xxxx xxxx xxxx xxxx"
#
# Production apps skip raw SMTP for services like Resend,
# SendGrid, AWS SES — same idea, friendlier API, better delivery.


# ------------------------------------------------------------
# PART 4 — As API endpoints (sketch for your main.py)
# ------------------------------------------------------------
#   POST /send-otp     body: {"email": "..."}
#       -> send_otp(email); return {"sent": True}
#       (Phase 5: send the email as a BACKGROUND TASK so the
#        user isn't waiting on the postal service)
#
#   POST /verify-otp   body: {"email": "...", "code": "..."}
#       -> verify_otp(); return 200 or raise HTTPException(401)
#
# Notice the CRUD shape hiding inside (lesson_28!):
#   create the code (C), check it on verify (R), expiry is
#   update-by-time (U), delete after use (D).


# ------------------------------------------------------------
# PART 5 — Exercises
# ------------------------------------------------------------

# EXERCISE 1 — resend policy.
#   Right now send_otp() happily overwrites an unexpired code.
#   Change it: if a live code exists for that email, keep it
#   and return the same one (or refuse). Which is kinder to
#   the user's inbox?


# EXERCISE 2 — attempt limit.
#   Add a third value to the store: attempts left = 5.
#   Each wrong guess drops it by 1; at 0, delete the code
#   ("too many tries — request a new OTP").


# EXERCISE 3 — the endpoint.
#   Write the two FastAPI routes from Part 4 into a scratch
#   app. Where does otp_store need to live so BOTH routes see
#   it? (Hint: same reason the Exercise-1 counter in lesson_31
#   had to live outside the function.)


# ============================================================
# ANSWERS
# ============================================================
# #1  "no OTP was sent to this email"
# #2  "wrong code"
# #3  "verified"               (correct code, inside 5 min)
# #4  "no OTP was sent..."     — the code deleted itself after
#     success. ONE-time password: verifying twice must fail.
#     Same rule as delete-twice = 404, from lesson_28.
