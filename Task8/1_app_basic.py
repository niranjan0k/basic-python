# Basic Streamlit App 
import streamlit as st

st.title("Wellcome to Streamlit!")
name = st.text_input("Enter Your Name")

if st.button("Greet Me"):
    if name:
        st.write(f"Hello {name}!")
    else:
        st.write("Please enter your name")