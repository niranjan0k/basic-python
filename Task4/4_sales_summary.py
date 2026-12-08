# Generate Summary report from File
with open("sales_data.txt", "r") as f:
    sales_data = [int(sale.replace("\n", "")) for sale in f.readlines()]
    print("Sales Data: ", sales_data)

    #
    print("=====Sales Summary Report=====")
    print("Total Sales      : ", sum(sales_data))
    print("Highest Sales    : ", max(sales_data))
    print("Lowest Sales     : ", min(sales_data))
    print("Average Sales    : ", round(sum(sales_data)/len(sales_data), 2))
    print("="*30)