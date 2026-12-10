# Mini Program : Safe Shopping Cart
cart = []

print("Safe Shopping Cart Enter prices (enter 'q' to quit)")

while True:
    user_input = input("Enter price: ")

    # Stop when user enters 'q'
    if user_input.lower() == 'q':
        break

    try:
        # Convert input to float
        price = float(user_input)

        if price < 0:
            raise ValueError("Price cannot be negative!")

        cart.append(price)
        print(f"Price Added: {price}")

    except ValueError:
        print("Invalid input! Please enter a number or 'q' to quit.")
    except Exception as e:
        print(f"Error: {e}")

# printing total items and total bill
print("\n" + "="*30)
print(f"Total items: {len(cart)}")
print(f"Total bill: {sum(cart):.2f}")