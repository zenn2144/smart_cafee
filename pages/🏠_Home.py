import streamlit as st
from styles import load_css

load_css()

st.markdown('<div class="card">', unsafe_allow_html=True)

st.title("🏠 Café Overview")

col1,col2,col3 = st.columns(3)

col1.metric("Customers Today","128","+12")
col2.metric("Orders Today","96","+8")
col3.metric("Revenue Today","₱12,540","+15%")

st.markdown("</div>", unsafe_allow_html=True)