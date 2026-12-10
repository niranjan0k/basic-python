# Magic Methods and Operator Overloading
class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def __str__(self):
        return f"Product(name={self.name}, price={self.price}, category={self.category})"

    def __add__(self, other):
        return self.price + other.price

    
    
product1 = Product("Laptop", 120000, "Electronics")
product2 = Product("Mobile", 12000, "Electronics")

print(product1)
print(product2)
print("="*30)
total_price = product1 + product2
print("product1 + product2: ", total_price)
print("Total Product Price: ", total_price)
