import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------
# 纯英文版本 · 无中文 · 不乱码
# --------------------------

st.set_page_config(page_title="Restaurant Revenue Analysis", layout="wide")
st.title("🍽️ Restaurant Revenue Analysis Tool")

# Generate sample data
@st.cache_data
def generate_data():
    np.random.seed(42)
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    periods = ["Breakfast", "Lunch", "Dinner", "Midnight"]
    dishes = ["Rice", "Noodles", "Bowl Meal", "Burger", "Salad"]
    
    data = []
    for _ in range(200):
        day = np.random.choice(days)
        period = np.random.choice(periods)
        dish = np.random.choice(dishes)
        customers = np.random.randint(5, 50)
        price = np.random.randint(15, 60)
        revenue = customers * price + np.random.randint(-20, 50)
        data.append([day, period, dish, customers, price, max(0, revenue)])
    
    return pd.DataFrame(data, columns=[
        "Day", "Period", "Dish", "Customers", "Avg_Price", "Revenue"
    ])

df = generate_data()

# Sidebar filters
with st.sidebar:
    st.header("Filters")
    days_selected = st.multiselect("Select Days", df["Day"].unique(), df["Day"].unique())
    periods_selected = st.multiselect("Select Periods", df["Period"].unique(), df["Period"].unique())
    rev_min, rev_max = st.slider(
        "Revenue Range", 
        0, int(df["Revenue"].max()), 
        (0, int(df["Revenue"].max()))
    )

# Apply filters
filtered = df[
    df["Day"].isin(days_selected) &
    df["Period"].isin(periods_selected) &
    (df["Revenue"] >= rev_min) &
    (df["Revenue"] <= rev_max)
]

# Key metrics
st.subheader("Key Metrics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${filtered['Revenue'].sum():,}")
col2.metric("Avg Daily Revenue", f"${filtered['Revenue'].mean():.0f}")
col3.metric("Total Customers", filtered["Customers"].sum())
col4.metric("Avg Price", f"${filtered['Avg_Price'].mean():.1f}")

# Charts
st.subheader("Data Visualization")
tab1, tab2, tab3 = st.tabs([
    "Revenue by Period", 
    "Revenue by Day", 
    "Dish Popularity"
])

with tab1:
    fig, ax = plt.subplots()
    d = filtered.groupby("Period")["Revenue"].sum()
    ax.bar(d.index, d.values)
    ax.set_title("Total Revenue by Period")
    st.pyplot(fig)

with tab2:
    fig, ax = plt.subplots()
    order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    d = filtered.groupby("Day")["Revenue"].sum().reindex(order)
    ax.plot(d.index, d.values, marker="o")
    ax.set_title("Revenue Trend by Day")
    st.pyplot(fig)

with tab3:
    fig, ax = plt.subplots()
    d = filtered.groupby("Dish")["Customers"].sum().sort_values()
    ax.barh(d.index, d.values)
    ax.set_title("Dish Sales by Customers")
    st.pyplot(fig)

# Show data
st.subheader("Filtered Data")
st.dataframe(filtered, use_container_width=True)