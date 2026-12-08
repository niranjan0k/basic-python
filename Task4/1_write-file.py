# Write sales record to a file 
sales = [1200, 450, 980, 1500, 3000]
with open("sales_data.txt", "w") as f:
    for sale in sales:
        # f.write(f"{sale}, ")
        f.write(f"{sale}\n")


with open("sales_data.txt", "r") as f:
    for sale in f.readlines():
        print("Sale price: ", sale)
