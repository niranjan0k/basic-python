# Discount 

def apply_discount(price, percent):
    if price > 0 and percent > 0:
        return price - (price * percent / 100)
    else:
        raise ValueError("Price and Percent must be greater than 0")

def flat_discount(price):
    if price > 0:
        return price - 50 # flat discount of 50 
    else:
        raise ValueError("Price must be greater than 0")