import csv

data = [{"supplier":"Farms","item":"Bread" , "unit_price": 4 },
    {"supplier":"Greens","item":"Eggs" , "unit_price": 1 },
    {"supplier":"Browns","item":"Milk" , "unit_price": 6 }]


with open("supplier.csv", "w", newline ="") as file:
    writer = csv.writer(file)
    headers = data[0].keys()
    writer.writerow(headers)

    for row in data:
        writer.writerow(row.values())

# with open("supplier.csv") as file:
#     low_price = float("inf")
#     cheap_supplier = ""
#     for row in csv.DictReader(file):
#         unit_price = int(row['unit_price'])
        
#         if low_price > unit_price:
#             low_price = unit_price
#             cheap_supplier = row["supplier"]
#     print(cheap_supplier)

def read_log(path):
    with open(path) as file:
        for row in csv.DictReader(file):
            yield row

read_logs = read_log("supplier.csv")
row1 = next(read_logs)
print(f"Generator: {row1}")


for log in read_logs:
    print(log)
try:
    next(read_logs)
except StopIteration:
    print("stream exhausted")


total = sum(int(r["unit_price"]) for r in read_log("supplier.csv"))
print(total)
    