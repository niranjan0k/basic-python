# Mini Dashboard
import streamlit as st


st.title("Simple Sales Dashboard")
st.write("Simple sales dashboard for demo purpose only.")

months = ["January", "February", "March", "April"]

sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}

selected_month = st.selectbox("Select Month", months)

# Display selected month and sales
st.write(f"Sales for {selected_month}:")
st.metric(label=selected_month, value=f"Rs.{sales[selected_month]}")

# Bar chart
st.subheader("Monthly Sales Chart")
# st.bar_chart(sales, x_label="Months", y_label="Price")

st.bar_chart(list(sales.values()), x_label="Months", y_label="Price")


