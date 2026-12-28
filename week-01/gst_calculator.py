product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
gst_rate = float(input("Enter GST percentage: "))

gst_amount = price * gst_rate / 100
total_price = price + gst_amount

print("\n----- GST BILL -----")
print("Product Name:", product_name)
print("Product Price: Rs.", price)
print("GST Rate:", gst_rate, "%")
print("GST Amount: Rs.", gst_amount)
print("Total Price: Rs.", total_price)