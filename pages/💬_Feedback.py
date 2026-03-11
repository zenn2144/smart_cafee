import streamlit as st
from styles import load_css

load_css()

st.title("💬 Customer Feedback")

name = st.text_input("Name")

rating = st.slider("Rate our café",1,5)

feedback = st.text_area("Write feedback")

if st.button("Submit"):

    st.balloons()

    st.success("Thank you for your feedback!")