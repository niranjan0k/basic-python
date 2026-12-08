# MAP function : Apply GST to list of prices

prices = [100, 250, 400, 1200, 50]

prices_with_gst = list(map(lambda y: y + (y * 0.18), prices))
print("Original Prices: ", prices)
print("Prices with GST: ", prices_with_gst)

