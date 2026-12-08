# Basic Function : Price after discount
def apply_discount(price, discount = 0):
    if discount > 60:
        raise ValueError("Discount cannot be greater than 60%.")
    if discount == 0:
        discount = 5 # default discount
    if price <= 0:
        raise ValueError("Price must be greater than 0.")
    
    return price - (price * discount / 100)

print(apply_discount(1000, 10))
print(apply_discount(500))