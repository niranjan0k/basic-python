# Mini Probelm : Menu Using Functions

# def add_price(price_list, price):
#     price_list.append(price)
#     return price_list

# def get_average_price(price_list):
#     total_amt = sum(price_list)
#     # total_amt = 0
#     # for price in price_list:
#     #     total_amt += price
#     total_nos = len(price_list)
#     return total_amt / total_nos

# def get_max_price(price_list):
#     # return max(price_list)
#     max_price = price_list[0]
#     for price in price_list:
#         if max_price < price:
#             max_price = price
#     return max_price

add_price = lambda price_list, price: price_list.append(price)
get_average_price = lambda price_list: sum(price_list) / len(price_list)
get_max_price = lambda price_list: max(price_list)

prices = []
while True:
    print("\nUser Menu:")
    print("1. Add Price")
    print("2. Show avarage price")
    print("3. Show higest price")
    print("Q. Quit")

    user_input = input("Your choice: ")
    if user_input == "1":
        user_entry = input("Enter price: ")
        if user_input.isdigit():
            prices.append(int(user_entry))
            continue
        else:
            print("Invalid input for price, try again.")
            continue
    elif user_input == "2":
        print()
        print("Price List are ", prices)
        print("Average price is ", get_average_price(prices))
    elif user_input == "3":
        print()
        print("Price List are ", prices)
        print("Highest price is ", get_max_price(prices))
    elif user_input.lower() == "q":
        print("Exiting the menu, Bye!")
        break