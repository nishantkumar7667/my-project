item = input("Enter item name: ")
quantity = int(input("Enter quantity in stock: "))
price = float(input("Enter price per item: "))

print("\n--- Stock Details ---")
print("Item:", item)
print("Quantity:", quantity)
print("Price per item:", price)
print("Total value of stock:", quantity * price)
