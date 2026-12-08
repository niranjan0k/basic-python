# creating a price dictionary variable
price_dict = {"Laptop": 50000.00, "Mobile": 20000.00, "Shirt": 1500.00, "Jeans": 2500.00, "Book": 500.00, "Pen": 50.00}

print(price_dict)

# adding new product to the price_dict
# price_dict["Tablet"] = 30000.00
# print(price_dict)

# updating the price of an existing product
price_dict["Mobile"] = 18000.00
print(price_dict)

# removing a product
price_dict.pop("Book", None)  # using pop() method to remove a product
print(price_dict)

# removing a product by other method

# deleting a product from the price_dict
# if "Pen" in price_dict:
#     del price_dict["Pen"]
# print(price_dict)

# price_dict.popitem()  # removes the last inserted item
# print(price_dict)

# average price of all products 
average_price = sum(price_dict.values()) / len(price_dict)
print("Avg price: ", average_price)

# printing the product with max price
max_val = 0
max_product = ""

min_val = 0
min_product = ""
for k, v in price_dict.items():
    if v > max_val:
        max_val = v
        max_product = k

    if v < min_val or min_val == 0:
        min_val = v
        min_product = k

print("Max price product: ", max_product, "=>", max_val)
print("Min price product: ", min_product, "=>", min_val)

# Other way 
max_product_name = max(price_dict, key=price_dict.get)
min_product_name = min(price_dict, key=price_dict.get)
print("Max price product: ", max_product_name, "=>", price_dict[max_product_name])
print("Min price product: ", min_product_name, "=>", price_dict[min_product_name])

# max_price_product = max(price_dict, key=price_dict.get)
# print(max(price_dict, key=price_dict.get))