# Loop control with conditions (break/continue)
daily_sales = [200, 1500, 0, 400, 50, -1, 300]
total_sales = 0
for sale in daily_sales:
    if sale < 0:
        print("Invalid sale amount encountered. Stopping the loop.")
        break
    elif sale == 0:
        print("No sales for today. Continuing to next day.")
        continue
    else:
        total_sales += sale
        print(f"Sale amount: {sale}")

print(f"Total sales: {total_sales:.2f}")