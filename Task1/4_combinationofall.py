# products = ["Laptop", "Mobile", "Tablet", "Shirt", "Jeans", "Book", "Pen"]
products = ["Laptop", "Mobile", "Shirt", "Jeans", "Jacket", "Book", "Pen"]
# price_dict = {"Laptop": 50000.00, "Mobile": 20000.00, "Tablet": 30000.00, "Shirt": 1500.00, "Jeans": 2500.00, "Book": 500.00, "Pen": 50.00}
price_dict = {"Laptop": 50000.00, "Mobile": 20000.00, "Shirt": 1500.00, "Jeans": 2500.00, "Jacket": 3000.00, "Book": 500.00, "Pen": 50.00}

# using propducts and price_dict creating product catalog with name, price and category
catalog = []
for product in products:
    price = price_dict.get(product, 0)
    if product in ["Laptop", "Mobile"]:
        category = "Electronics"
    elif product in ["Shirt", "Jeans", "Jacket"]:
        category = "Clothing"
    else:
        category = "Stationery"
    
    catalog.append((product, price, category))

# printing the catalog
print(catalog)

category_to_products = {}
for product, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append((product))

# printing the dictionary of category to products
print(category_to_products)


# printing the products that has max no of products in a category
max_len = 0
for category, products in category_to_products.items():
    if len(products) > max_len:
        max_len = len(products)
        max_category = category

print("Category with max products: ", max_category, "=>", category_to_products[max_category])

# Other way to find the category with max products
# max_category = max(category_to_products, key=lambda k: len(category_to_products[k]))
# print("Category with max products: ", max_category, "=>", category_to_products[max_category])