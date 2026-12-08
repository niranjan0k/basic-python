products = [("Laptop", 50000, "Electronics"), ("Mobile", 20000, "Electronics"), 
            ("Shirt", 1500, "Clothing"), ("Jeans", 2500, "Clothing"), 
            ("Book", 500, "Stationery"), ("Pen", 50, "Stationery")]

# creating a set of categories from the products list
categories = set([product[2] for product in products])
print(categories)

# adding a new category to the sets and shoing that duplicates are ignored
categories.add("Footwear")
categories.add("Electronics")

# printing the updated categories set
print(categories)

# checking if a category exists in the set
print("Electronics" in categories)

# total no of unique categories
print(len(categories))
