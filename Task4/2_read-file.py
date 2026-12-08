# Read file in different way
with open("sales_data.txt", "r") as f:
    print("Sales Data: ", f.read())
    f.seek(0)
    print("Fist Line Sale Data: ", f.readline())
    f.seek(0)
    sale_data = []
    for s in f.readlines():
        sale = s.replace("\n", "")
        sale_data.append(int(sale))
    print("List of Sales Data: ", sale_data)
