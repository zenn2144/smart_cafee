import streamlit as st
import pandas as pd
from styles import load_css

load_css()

st.title("☕ Café Sales Dashboard")

# Sample data
df = pd.DataFrame({
    "Coffee": ["Latte", "Espresso", "Mocha", "Cappuccino"],
    "Orders": [40, 25, 30, 20],
    "Revenue": [200, 125, 180, 150]
})

# Sidebar filter
st.sidebar.header("Filters")
selected_coffee = st.sidebar.multiselect(
    "Select Coffee Type",
    df["Coffee"],
    default=df["Coffee"]
)

filtered_df = df[df["Coffee"].isin(selected_coffee)]

# Metrics (dashboard cards)
col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", int(filtered_df["Orders"].sum()))
col2.metric("Total Revenue", f"${filtered_df['Revenue'].sum()}")
col3.metric("Best Seller", filtered_df.sort_values("Orders", ascending=False).iloc[0]["Coffee"])

# Tabs for better layout
tab1, tab2, tab3 = st.tabs(["📊 Sales Chart", "📈 Revenue Chart", "📋 Data Table"])

with tab1:
    st.subheader("Orders per Coffee")
    st.bar_chart(filtered_df.set_index("Coffee")["Orders"])

with tab2:
    st.subheader("Revenue per Coffee")
    st.line_chart(filtered_df.set_index("Coffee")["Revenue"])

with tab3:
    st.subheader("Sales Data")
    st.dataframe(filtered_df)

st.success("Dashboard Loaded Successfully!")