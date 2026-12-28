product_name = input("Enter product name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per product: "))
discount = float(input("Enter discount percentage: "))
subtotal = quantity * price
discount_amount = subtotal * discount / 100
final_total = subtotal - discount_amount

print("\n----- INVOICE BILL -----")
print("Product Name:", product_name)
print("Quantity:", quantity)
print("Price:", price)
print("Subtotal: Rs.", subtotal)
print("Discount:", discount, "%")
print("Discount Amount: Rs.", discount_amount)
print("Final Total: Rs.", final_total)