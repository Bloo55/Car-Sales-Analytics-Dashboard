import streamlit as st
import pandas as pd

# Load data
df = pd.read_csv("CAR DETAILS FROM CAR DEKHO.csv")
st.title("🚗 Car Sales Analytics Dashboard")
st.markdown("""
Analyze vehicle pricing trends, manufacturer performance,
fuel type differences, and mileage impacts using over
4,000 vehicle listings.
""")
# Metrics
st.subheader("Key Metrics")
df["manufacturer"] = df["name"].str.split().str[0]
df["car_age"] = 2026 - df["year"]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Cars", len(df))

with col2:
    st.metric(
        "Average Price",
f"₹{df['selling_price'].mean():,.0f}"    )

with col3:
    st.metric(
        "Average KM Driven",
        f"{df['km_driven'].mean():,.0f}"
    )
# Filter
st.subheader("Filter Vehicles")

st.sidebar.header("Filters")

year_selected = st.sidebar.slider(    "Minimum Vehicle Year",
    int(df["year"].min()),
    int(df["year"].max()),
    int(df["year"].min())
)
fuel_selected = st.sidebar.selectbox(
    "Fuel Type",
    ["All"] + list(df["fuel"].unique())
)

transmission_selected = st.sidebar.selectbox(
    "Transmission",
    ["All"] + list(df["transmission"].unique())
)
filtered_df = df.copy()

if fuel_selected != "All":
    filtered_df = filtered_df[filtered_df["fuel"] == fuel_selected]

if transmission_selected != "All":
    filtered_df = filtered_df[filtered_df["transmission"] == transmission_selected]

filtered_df = filtered_df[
    filtered_df["year"] >= year_selected
]

fuel_prices = (
    filtered_df.groupby("fuel")["selling_price"]
    .mean()
    .sort_values(ascending=False)
)

st.bar_chart(fuel_prices)

st.subheader("Mileage vs Selling Price")

chart_data = filtered_df[["km_driven", "selling_price"]]

st.scatter_chart(
    chart_data,
    x="km_driven",
    y="selling_price"
)

top_brands = (
    filtered_df.groupby("manufacturer")["selling_price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

st.subheader("Top 10 Manufacturers by Average Price")
st.bar_chart(top_brands)

st.write(f"Showing {len(filtered_df)} vehicles")

st.dataframe(filtered_df.head(50))
st.subheader("Vehicle Age vs Selling Price")

st.scatter_chart(
    filtered_df,
    x="car_age",
    y="selling_price"
) 
st.subheader("Business Insights")

most_expensive_brand = (
    filtered_df.groupby("manufacturer")["selling_price"]
    .mean()
    .sort_values(ascending=False)
    .index[0]
)

highest_price = (
    filtered_df.groupby("manufacturer")["selling_price"]
    .mean()
    .max()
)

st.success(
    f"The highest average selling price belongs to {most_expensive_brand} "
    f"with an average price of ₹{highest_price:,.0f}"
)
st.subheader("Selling Price Distribution")

price_bins = pd.cut(
    filtered_df["selling_price"],
    bins=[0, 200000, 400000, 600000, 800000, 1000000, 2000000, 10000000],
    labels=[
        "0-2L",
        "2L-4L",
        "4L-6L",
        "6L-8L",
        "8L-10L",
        "10L-20L",
        "20L+"
    ]
)

price_distribution = price_bins.value_counts().sort_index()

st.bar_chart(price_distribution)

manufacturer_count = (
    filtered_df["manufacturer"]
    .value_counts()
    .head(10)
)

st.subheader("Top Manufacturers by Number of Listings")
st.bar_chart(manufacturer_count)

most_common_brand = (
    filtered_df["manufacturer"]
    .value_counts()
    .index[0]
)

most_common_count = (
    filtered_df["manufacturer"]
    .value_counts()
    .iloc[0]
)

st.info(
    f"{most_common_brand} has the most listings with "
    f"{most_common_count:,} vehicles."
)
