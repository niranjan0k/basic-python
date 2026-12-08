# Process Multiple Orders
orders = [1200, 2500, 800, 1750, 3000]

total_order_having_discount = 0
total_discount_amount = 0
total_final_amount = 0
print("="*90)
for order in orders:
    discount = 0
    if order >= 2000:
        discount = order * 0.15
    elif 1500 <= order < 2000:
        discount = order * 0.10
    elif 1000 <= order < 1500:
        discount = order * 0.07
    else:
        discount = 0
        # print(f"No discount available for order amount {order}.")
    
    # calculating tax and final amount
    final_amt = order - discount
    total_final_amount += final_amt
    if discount > 0:
        total_order_having_discount += 1
        total_discount_amount += discount
        
    # printing the order details here
    print(f"Order Amount -> {order:.2f} Discount Amount -> {discount:.2f} Final Amount -> {final_amt:.2f}")
   

if total_final_amount > 0:
    print("="*90)
    print(f"Total Order Amount -> {sum(orders):.2f} Total Discount Amount -> {total_discount_amount:.2f} Total Final Amount -> {total_final_amount:.2f}")
    print("="*90)
    print(f"Total Orders having Discount -> {total_order_having_discount}")
    print(f"Total Discount Amount -> {total_discount_amount:.2f}")


