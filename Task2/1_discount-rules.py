# Discount Rules
while True:
    user_input = input("Enter order amount: ")
    if user_input.isdigit():
        break
    else:
        print("Invalid input. Please enter a numeric value.")

order_amt = int(user_input)
discount = 0
if order_amt >= 2000:
    discount = order_amt * 0.15
elif 1500 <= order_amt < 2000:
    discount = order_amt * 0.10
elif 1000 <= order_amt < 1500:
    discount = order_amt * 0.07
else:
    discount = 0
    print("No discount available for order amount less than 1000.")

# calculating tax and final amount
tax_rate = 0.05
subtotal_amt = order_amt - discount
tax_amt = subtotal_amt * tax_rate
final_amt = subtotal_amt + tax_amt

print("="*25)
print("Order amount : {:.2f}".format(order_amt))
print("Discount     : {:.2f}".format(discount))
print("Subtotal     : {:.2f}".format(subtotal_amt))
print("Tax (5%)     : {:.2f}".format(tax_amt))
print("="*25)
print("Final amount : {:.2f}".format(final_amt))
print("="*25)