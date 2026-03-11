import streamlit as st
import time
from styles import load_css

load_css()

st.title("🛒 Your Cart")

# Get cart
cart = st.session_state.get("cart", [])

if len(cart) == 0:
    st.info("Your cart is empty ☕")

else:

    total = 0

    st.subheader("Items in Cart")

    for i,item in enumerate(cart):

        col1,col2,col3,col4,col5 = st.columns([2,2,1,2,1])

        col1.write(item["coffee"])
        col2.write(item["size"])
        col3.write(item["qty"])
        col4.write(f"₱{item['price']}")

        if col5.button("❌", key=i):
            st.session_state.cart.pop(i)
            st.rerun()

        total += item["price"]

    st.divider()

    st.subheader(f"💰 Total: ₱{total}")

    st.divider()

    # PAYMENT
    st.subheader("💳 Payment")

    method = st.radio(
        "Choose Payment Method",
        ["Cash","GCash","Credit Card"]
    )

    if method == "GCash":
        st.text_input("GCash Number")

    if method == "Credit Card":
        st.text_input("Card Number")
        st.text_input("Expiry Date")
        st.text_input("CVV")

    if st.button("Pay Now"):

        st.subheader("Processing Payment")

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.02)
            progress.progress(i+1)

        st.success("✅ Payment Successful!")

        # Save order to history
        if "history" not in st.session_state:
            st.session_state.history = []

        st.session_state.history.append(cart.copy())

        # Receipt
        st.subheader("🧾 Receipt")

        for item in cart:
            st.write(
                f"{item['coffee']} ({item['size']}) x{item['qty']} — ₱{item['price']}"
            )

        st.success(f"Total Paid: ₱{total}")

        # Clear cart
        st.session_state.cart = []