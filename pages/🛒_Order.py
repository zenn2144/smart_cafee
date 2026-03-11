import streamlit as st
from styles import load_css

load_css()

st.title("☕ Smart Café Menu")

# CART SYSTEM
if "cart" not in st.session_state:
    st.session_state.cart = []

st.sidebar.markdown(f"🛍 Cart Items: **{len(st.session_state.cart)}**")

# COFFEE MENU DATA
menu = {
"Latte":{"price":120,"img":"https://cdn-icons-png.flaticon.com/128/12412/12412167.png"},
"Espresso":{"price":90,"img":"https://cdn-icons-png.flaticon.com/128/2391/2391718.png"},
"Cappuccino":{"price":130,"img":"https://cdn-icons-png.flaticon.com/128/265/265369.png"},
"Mocha":{"price":140,"img":"https://cdn-icons-png.flaticon.com/128/6451/6451281.png"}
}

# BURGER MENU
burger_menu = {
"Cheese Burger":{"price":150,"img":"https://cdn-icons-png.flaticon.com/512/1046/1046784.png"},
"Double Burger":{"price":200,"img":"https://cdn-icons-png.flaticon.com/512/3075/3075977.png"}
}

# SMART RECOMMENDATION
st.subheader(" Coffee Recommendation")

weather = st.selectbox(
"Weather Today",
["Hot","Cold","Rainy"]
)

if weather == "Hot":
    st.info("Recommended: Iced Latte ☕")
elif weather == "Cold":
    st.info("Recommended: Cappuccino ☕")
else:
    st.info("Recommended: Mocha ☕")

st.divider()

# COFFEE MENU
st.subheader("☕ Coffee Menu")

cols = st.columns(4)

for i,(coffee,data) in enumerate(menu.items()):

    with cols[i % 4]:

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.image(data["img"], width=120)

        st.subheader(coffee)

        st.write(f"Base Price: ₱{data['price']}")

        # SIZE OPTION
        size = st.selectbox(
            "Size",
            ["Small","Medium","Large"],
            key=f"size_{coffee}"
        )

        qty = st.slider(
            "Quantity",
            1,5,
            key=f"qty_{coffee}"
        )

        price = data["price"]

        if size == "Medium":
            price += 20
        elif size == "Large":
            price += 40

        total = price * qty

        if st.button("🛒 Add to Cart", key=f"btn_{coffee}"):

            st.session_state.cart.append({
                "coffee": coffee,
                "size": size,
                "qty": qty,
                "price": total
            })

            st.success(f"{coffee} ({size}) added to cart!")

        st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# BURGER MENU
st.subheader("🍔 Burger Menu")

cols2 = st.columns(2)

for i,(burger,data) in enumerate(burger_menu.items()):

    with cols2[i]:

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.image(data["img"], width=120)

        st.subheader(burger)

        st.write(f"Price: ₱{data['price']}")

        qty = st.slider(
            "Quantity",
            1,5,
            key=f"bqty_{burger}"
        )

        total = data["price"] * qty

        if st.button("🛒 Add Burger", key=f"burger_{burger}"):

            st.session_state.cart.append({
                "coffee": burger,
                "size": "-",
                "qty": qty,
                "price": total
            })

            st.success(f"{burger} added to cart!")

        st.markdown('</div>', unsafe_allow_html=True)