import streamlit as st

st.title("Price Calculator")
price = st.number_input("Enter Product Price")
discount = st.slider("Select Discount Percent", 0, 50, 10)
if st.button("Calculate Discount"):
    discount_amt = (price * discount / 100)
    final_price = round(price - discount_amt, 2)
    st.success(f"Final Price: {final_price:.2f}")
    st.write(f"Original Price: {price:.2f}")
    st.write(f"Discount: {discount:.2f}%")
    st.write(f"Final Price: {final_price:.2f}")


    # Comparision
    st.write("Comparision:")
    table_data = [
        ["Before", "After", "Discount"],
        [f"{price:.2f}", f"{final_price:.2f}", f"{discount_amt:.2f}"]
    ]

    st.table(table_data)