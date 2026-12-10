# Bill calculator with error handling
prices = [120, 350, 'abc', 500, -200, 800]

# Single line expression with no error handling
total_price = sum(list(filter(lambda x: isinstance(x, int) and x > 0, prices)))
print("Single Expression Total Price: ", total_price)

# With error handling 
total_price = 0
for price in prices:
    try:
        if price >= 0:
            total_price += price
        else:
            raise ValueError("Negative price not allowed.")
    except (ValueError, TypeError) as e:
        print("Invalid price.", e)
        continue

print("Total Price: ", total_price)