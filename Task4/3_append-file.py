# Append New Sales
with open("sales_data.txt", "a+") as f:
    f.writelines(["5000\n", "2500\n", "1700\n"])
    # f.write("5000")
    # f.write("2500")
    # f.write("1700")

# Reopen and printing the data 
f = open("sales_data.txt")
lines = f.readlines()
f.close()

for l in lines:
    print("Sale Price: ", l)
print("Total no of Line: ", len(lines))