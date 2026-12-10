# Mini Project: Simple Inventory System (OOP Only)
class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def __str__(self):
        return f"Product(name={self.name}, price={self.price}, category={self.category})"

    def __add__(self, other):
        return self.price + other.price

class Inventory:
    products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"Product {product.name} added.")

    def remove_product(self, name):
        for p in self.products:
            if (p.name.lower() == name.lower()):
                self.products.remove(p)
                print(f"Product {p.name} removed")
                return
        print(f"Product {name} not found.")

    def get_total_values(self):  # sum prices of all products
        return sum(p.price for p in self.products)

    def show_all_products(self): # print info for all product 
        if not self.products:
            print("Empty inventory")

        print("------All Prodcuts Detalis------")
        for p in self.products:
            print(p) 


class Store:
    def __init__(self, store_name):
        self.store_name = store_name
        self.inventory = Inventory() # Inverory object

    def add_new_product(self):
        name = input("Enter product name: ")
        price = int(input("Enter product price: "))
        category = input("Enter product category: ")
        self.inventory.add_product(Product(name, price, category))
        
    def show_summary(self): # print total items and value
        print(f"\n\n========= {self.store_name} Product Summary ==========")
        print("Total Items: ", len(self.inventory.products))
        print("Total Values: ", self.inventory.get_total_values())
        self.inventory.show_all_products()


store = Store("Niranjan Electronics")

# Adding product 
store.inventory.add_product(Product("Laptop", 80000, "Electronics"))
store.inventory.add_product(Product("Moblie", 18000, "Electronics"))
store.inventory.add_product(Product("Mouse", 800, "Accessories"))
store.inventory.add_product(Product("Keyboard", 1200, "Accessories"))

# Showing summary
store.show_summary()

p1 = store.inventory.products[0]
p2 = store.inventory.products[1]
print(f"\nProduct {p1.name} + Product {p2.name} : ", p1 + p2, "\n")

# User Input product add
store_name = input("Enter your Store Name: ")
my_store = Store(store_name)

my_store.add_new_product()
my_store.add_new_product()
my_store.add_new_product()

# summary
my_store.show_summary()
