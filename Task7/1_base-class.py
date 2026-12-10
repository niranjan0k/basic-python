# Basick Class and Object Creation
class Product:
    name = "Laptop"
    category = "Electronics"
    price = 120000

    def get_info(self):
        print("="*30)
        print(f"{'Product Name':<18}: ", self.name, f"\n{'Product Category':<18}: ", self.category, f"\n{'Price':<18}: ", self.price)

    def apply_discount(self, percent):
        if percent > 0:
            return self.price - round(self.price * percent / 100, 2)
        else:
            raise ValueError("Discount percent value must greater than 0.")


p1 = Product()
p2 = Product()

p2.name = "Book"
p2.price = 1200
p2.category = "Stationery"

print("\nProduct Details of Object 1")
p1.get_info()
print(f"{'Discounted Price':<18}: ", p1.apply_discount(20))

print("\n\nProduct Details of Object 2")
p2.get_info()
print(f"{'Discounted Price':<18}: ", p2.apply_discount(10))