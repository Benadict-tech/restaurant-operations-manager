import json, csv

menu = [
    {"name": "Burger", "price": 250, "stock": 5},
    {"name": "Fries",  "price": 120, "stock": 0},
    {"name": "Shake",  "price": 180, "stock": 3}]


try:
    with open("menu_export.json", "w",encoding="utf-8") as f:
        json.dump(menu, f ,indent = 2) 

    with open("menu_export.json") as f:
        menu_loaded = json.load(f)
    if menu_loaded != menu:
        raise FileNotFoundError("Missing file")

    print(menu_loaded == menu)
except:
    raise FileNotFoundError("Missing file")


data = [{"supplier":"Farms","item":"Bread" , "unit_price": 4 },
    {"supplier":"Greens","item":"Eggs" , "unit_price": 1 },
    {"supplier":"Browns","item":"Milk" , "unit_price": 6 }]


with open("supplier.csv", "w", newline ="") as file:
    writer = csv.writer(file)
    headers = data[0].keys()
    writer.writerow(headers)

    for row in data:
        writer.writerow(row.values())

with open("supplier.csv") as file:
    low_price = float("inf")
    cheap_supplier = ""
    for row in csv.DictReader(file):
        unit_price = int(row['unit_price'])
        
        if low_price > unit_price:
            low_price = unit_price
            cheap_supplier = row["supplier"]
    print(cheap_supplier)