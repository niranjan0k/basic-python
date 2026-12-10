# Constructor and Encapusulation
class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.__price = price
        self.category = category

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price > 0:
            self.__price = price
            print(f"Product price updated to {self.__price}")
        else:
            raise ValueError("Product price must be greater than zero.")

p1 = Product("Laptop", 120000, "Electronics")

# print("Product Price: ", p1.__price) # it will throw error AttributeError: 'Product' object has no attribute '__price'
print("Product Price: ", p1.get_price())
p1.set_price(90000) # Updating price using setter method
print("Updated Product Price: ", p1.get_price())
