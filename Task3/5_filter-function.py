# Filter function : Filter Expensive Products
prices = [100, 250, 400, 1200, 50, 2000, 850]

# creating list of prices greater than 500
expensive_prices = list(filter(lambda x: x > 500, prices))
print("Expensive Prices: ", expensive_prices)

# creating another list of prices less than or equal to 500
cheap_prices = list(filter(lambda x: x <= 500, prices))
print("Cheap Prices: ", cheap_prices)
