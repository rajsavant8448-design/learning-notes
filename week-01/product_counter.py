products = [
    {"name": "Laptop", "category": "Electronics"},
    {"name": "Mobile", "category": "Electronics"},
    {"name": "Shirt", "category": "Clothing"},
    {"name": "Jeans", "category": "Clothing"},
    {"name": "Mouse", "category": "Electronics"},
    {"name": "Shoes", "category": "Footwear"}
]
category_count = {}

for product in products:
    category = product["category"]

    if category in category_count:
        category_count[category] += 1
    else:
        category_count[category] = 1

print("----- PRODUCT CATEGORY COUNT -----")

for category, count in category_count.items():
    print(category, ":", count)