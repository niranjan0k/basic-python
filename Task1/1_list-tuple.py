products = [("Laptop", 50000, "Electronics"), ("Mobile", 20000, "Electronics"), 
            ("Shirt", 1500, "Clothing"), ("Jeans", 2500, "Clothing"), 
            ("Book", 500, "Stationery"), ("Pen", 50, "Stationery")]

# printing the length of the product list
print(len(products))

# printing second 2nd product from product list
print(products[1])

# printing last product from product list
print(products[-1])

# Appending two new products to the product list
products.append(("Tablet", 30000, "Electronics"))
products.append(("Jacket", 4000, "Clothing"))

# printing the updated product list
print(products)

# converting the tuple to a list
product_list = [list(product) for product in products]
print(product_list)

# converting the list back to a tuple
product_tuple = [tuple(product) for product in product_list]
print(product_tuple)