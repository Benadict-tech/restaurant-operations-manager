try: 
    product_name = input("Enter product name : ")
    price = float(input("Enter the price : "))
    quantity = int(input("Enter the quantity : "))
except ValueError:
    print("Thats not a number")
except ZeroDivisionError:
    print("Value cannot be zero")
else:
    print(f"The total value is {price * quantity}")
finally:
    print("Order attempt logged")

