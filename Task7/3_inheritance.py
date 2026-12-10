# Inheritence - Single Level
class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print("="*30)
        print(f"{'Product Name':<18}: ", self.name, f"\n{'Product Category':<18}: ", self.category, f"\n{'Price':<18}: ", self.price)

    def apply_discount(self, percent):
        if percent > 0:
            return self.price - round(self.price * percent / 100, 2)
        else:
            raise ValueError("Discount percent value must greater than 0.")


class ElectronicProduct(Product): # inheriting the product class 
    def __init__(self, name, price, category, warranty_years):
        super().__init__(name, price, category)
        self.warranty_years = warranty_years

    def get_info(self): # Overriding the method
        print("="*30)
        print(f"{'Product Name':<18}: ", self.name, 
              f"\n{'Product Category':<18}: ", self.category, 
              f"\n{'Price':<18}: ", self.price,
              f"\n{'Warranty':<18}: ", f"{self.warranty_years} Years")
        
p1 = ElectronicProduct("Laptop", 120000, "Electronics", 5)
p2 = ElectronicProduct("Mobile", 19000, "Electronics", 3)


print("\nProduct Details of Object 1")
p1.get_info()
print(f"{'Discounted Price':<18}: ", p1.apply_discount(20))

print("\n\nProduct Details of Object 2")
p2.get_info()
print(f"{'Discounted Price':<18}: ", p2.apply_discount(10))