# Inheritence - Single Level
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_info(self):
        print("="*30)
        print(f"{'Product Name':<18}: ", self.name, f"\n{'Price':<18}: ", self.price)

    def apply_discount(self, percent):
        if percent > 0:
            return self.price - round(self.price * percent / 100, 2)
        else:
            raise ValueError("Discount percent value must greater than 0.")


class Laptop(Product): # inheriting the product class 
    def __init__(self, name, price, ram, processor):
        super().__init__(name, price)
        self.ram = ram
        self.processor = processor

    def get_info(self): # Overriding the method
        print("="*30)
        print(f"{'Product Name':<18}: ", self.name, 
              f"\n{'Price':<18}: ", self.price,
              f"\n{'RAM':<18}: ", self.ram, 
              f"\n{'Processor':<18}: ", self.processor)

class Mobile(Product):
    def __init__(self, name, price, camera, battery):
        super().__init__(name, price)
        self.camera = camera
        self.battery = battery

    def get_info(self):
        print("="*30)
        print(f"{'Product Name':<18}: ", self.name, 
                f"\n{'Price':<18}: ", self.price,
                f"\n{'Camera':<18}: ", self.camera, 
                f"\n{'Battery':<18}: ", self.battery)

# Creating objects  
l1 = Laptop("Dell Inspiron", 60000, "16GB", "i7")
l2 = Laptop("HP Elitebook", 55000, "8GB", "i5")
m1 = Mobile("iPhone 15", 90000, "50MP", "4000mAh")
m2 = Mobile("Samsung S24", 70000, "120MP", "5000mAh")

# for loop creation 
procucts = [l1, m1, l2, m2]
for p in procucts:
    p.get_info() # Same fuction call 


# print("\nProduct Details of Laptop 1")
# l1.get_info()
# print(f"{'Discounted Price':<18}: ", l1.apply_discount(20))
# print("\nProduct Details of Laptop 2")
# l2.get_info()
# print(f"{'Discounted Price':<18}: ", l2.apply_discount(15))

# print("\n\nProduct Details of Mobile 1")
# m1.get_info()
# print(f"{'Discounted Price':<18}: ", m1.apply_discount(5))
# print("\n\nProduct Details of Mobile 2")
# m2.get_info()
# print(f"{'Discounted Price':<18}: ", m2.apply_discount(10))