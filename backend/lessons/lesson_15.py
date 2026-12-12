from datetime import datetime, timedelta, time
ordered_at = datetime.now()

# eta = ordered_at + timedelta(minutes=40)

# eta_f = eta.strftime("%d %b %Y, %I:%M %p")


# print(eta_f)

open_time = time(12, 0)
close_time = time(22, 0)
# current_time = now.time()

# print(current_time)

if open_time <= ordered_at.time() and close_time >= ordered_at.time():
    print("kitchen opened")
else:
    print("Kitchen closed")

# supplier_invoice = "01/11/2026"
# strip = datetime.strptime(supplier_invoice,"%d/%m/%Y").date()
# eta = datetime.now().date()
# # print(type(strip),type(eta))

# remaining_days = eta - strip
# print(remaining_days)

# time = ordered_at.isoformat()
# print(time)

