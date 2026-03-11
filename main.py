import streamlit as st
from styles import load_css

st.set_page_config(page_title="Smart Café", page_icon="☕", layout="wide")

load_css()

st.markdown("""
<div class="hero">

<h1>☕ Welcome to Smart Café</h1>

<p>Order your favorite coffee with our smart café system</p>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="card">

### WHAT YOU CAN DO:

🤎 Browse coffee menu  
🛒 Add items to cart  
💳 Simulate payment  
🧾 Generate receipt  
⭐ View order history
</div>
""", unsafe_allow_html=True)