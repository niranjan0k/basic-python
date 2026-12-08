# Create product info file (User Input)
products = []
for i in range(1, 4):
    name = input(f"Enter product {i} name: ")
    price = input(f"Enter price of {name}: ")
    products.append(f"{name} | {price}")

# Writing the products into products.txt
with open("products.txt", "w") as f:
    for product in products:
        f.writelines(f"{product}\n")

# Reading the prodcut from products.txt
print("======Product Info Details======")
with open("products.txt", "r") as f:
    i = 1
    for product in f.readlines():
        print(f"Product {i}: ", product.strip())
        i += 1