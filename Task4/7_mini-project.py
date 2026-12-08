# Mini Project : Export Discounted Prices
prices = {
    "Mouse": 500,
    "Keyboard": 800,
    "Monitor": 7000,
    "Pendrive": 400,
    "Camera": 5000
}
user_entry = input("Enter discount percent: ")
if not user_entry.isdigit():
    print("Invalid discount percent entry, please enter only digits.")

discount = float(user_entry)

total_items = 0
avg_discount = 0
with open("discount_report.txt", "w") as f:
    f.write(f"{'Product Name':<15} | {'Original Price':<15} | {'Discounted Price':<15}\n")
    f.write("-"*50 + "\n")
    total_discount = 0
    for k, v in prices.items():
        discounted_price = round(v - (v * discount / 100))
        total_discount += discounted_price
        f.write(f"{k:<15} | {v:<15.2f} | {discounted_price:<15.2f}\n") # help to format the string
    total_items = len(prices.keys())
    avg_discount = round(total_discount / total_items, 2)

    # Adding grand total amount here 
    f.write("="*50 + "\n")   
    f.write(f"{f'Total({total_items})':<15} | {sum(prices.values()):<15.2f} | {total_discount:<15.2f}\n")

# Reading the content from the discount_report.txt
with open("discount_report.txt", "r") as f:
    content = f.read()
    print(content.strip())
    print("="*50)
    print(f"Total Items: ", total_items)
    print("Average Discounted Price: ", avg_discount)
    print("="*50)
