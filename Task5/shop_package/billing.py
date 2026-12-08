
def calculate_total(prices):
    return sum(prices)

def apply_tax(amount):
    if amount > 0:
        return amount + amount * 0.05 # 5% tax applied
    else:
        raise ValueError("Amount must be greater then 0.")