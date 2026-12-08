# User Menu (while loop + break/continue)
orders = []
while True:
    print("\nUser Menu:")
    print("1. Enter order amount")
    print("2. Show all orders and total after discount")
    print("Q. Quit")
    user_input = input("Your choice: ")
    if user_input == '1':
        user_entry = input("Enter order amount: ")
        if user_entry.isdigit():
            orders.append(int(user_entry))
            print(f"Order amount {user_entry} added.")
        else:
            print("Invalid input. Please enter a numeric value.")
            continue
    elif user_input == '2':
        # Show all orders and total after discount
        if not orders:
            print("No orders to display.")
            continue
        else:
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
    elif user_input.lower() == 'q':
        print("Exiting the menu. Bye!")
        break