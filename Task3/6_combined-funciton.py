# Combined Utility Function
def process_prices(prices):
    # Applying 10% discount of each prices
    discounted_prices = list(map(lambda x : x - (x * 0.1), prices))

    # Appllying filter of discounted prices that are above 300
    filtered_prices = list(filter(lambda x: x > 300, discounted_prices))

    # Printing all
    print("Discounted Prices: ", discounted_prices)
    print("Filter Prices: ", filtered_prices)

prices = [100, 250, 400, 1200, 50, 2000, 850, 1000, 1500, 1800]
# process_prices(prices)
process_prices([100, 500, 900, 50, 750])