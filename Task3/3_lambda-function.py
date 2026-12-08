# Lambda Function : GST Calculator

gst = lambda price: price + (price * 0.18)

print(gst(100))

def apply_discount(price, discount = 0):
    if discount > 60:
        raise ValueError("Discount cannot be greater than 60%.")
    if discount == 0:
        discount = 5 # default discount
    if price <= 0:
        raise ValueError("Price must be greater than 0.")
    
    return price - (price * discount / 100)

# Now, creating lambda function to get final price after discount and GST
final_price = lambda price, discount: gst(apply_discount(price, discount))
print(final_price(100, 10))
print(final_price(50, 0))