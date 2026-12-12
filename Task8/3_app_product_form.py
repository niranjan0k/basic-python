# App Product Form
import streamlit as st

st.title("Product Form")

# SideBar detials
st.sidebar.title("Add Product Details")

product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox("Category", ["Electronics", "Clothing", "Grocery", "Books", "Accessories"])
price = st.sidebar.number_input("Price", min_value=0.0, value=0.0)

if st.sidebar.button("Add Product"):
    if product_name and price > 0:
        st.success(f"Product '{product_name}' added successfully!")
        
        st.subheader("Product Details") 
        st.write(f"Product Name: {product_name}")
        st.write(f"Category: {category}")
        st.write(f"Price: {price:.2f}")
    else:
        st.warning("Please enter product name and valid price")