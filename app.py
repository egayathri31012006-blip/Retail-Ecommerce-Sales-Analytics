import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# RETAIL & E-COMMERCE SALES ANALYTICS DASHBOARD
# Stack: Python | Pandas | Streamlit | Plotly
# ============================================================

st.set_page_config(
    page_title="Retail & E-commerce Sales Analytics",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Retail & E-commerce Sales Analytics Dashboard")
st.caption("A business intelligence dashboard for sales, profit, products, customers and regional performance.")

REQUIRED_COLUMNS = [
    "order_id", "order_date", "customer_id", "region", "city",
    "category", "product", "quantity", "unit_price", "unit_cost", "discount"
]

@st.cache_data
def load_demo_data():
    """Return reproducible demonstration data. Replace with a real dataset for business use."""
    rows = [
        [5001,"2026-01-03","C001","South","Chennai","Electronics","Wireless Mouse",2,650,390,0.05],
        [5002,"2026-01-04","C002","North","Delhi","Home & Kitchen","Mixer Grinder",1,3200,2300,0.10],
        [5003,"2026-01-06","C003","West","Mumbai","Fashion","Men's T-Shirt",3,499,250,0.00],
        [5004,"2026-01-08","C004","South","Bengaluru","Electronics","Headphones",1,1800,1100,0.05],
        [5005,"2026-01-10","C005","East","Kolkata","Home & Kitchen","Water Bottle",4,350,150,0.00],
        [5006,"2026-01-13","C001","South","Chennai","Fashion","Women's Kurti",2,899,450,0.10],
        [5007,"2026-01-16","C006","West","Pune","Electronics","Keyboard",1,1200,720,0.05],
        [5008,"2026-01-19","C007","North","Jaipur","Fashion","Jeans",2,1499,800,0.15],
        [5009,"2026-01-22","C008","East","Kolkata","Home & Kitchen","Cookware Set",1,2400,1600,0.05],
        [5010,"2026-01-26","C009","South","Hyderabad","Electronics","USB-C Charger",3,799,420,0.00],
        [5011,"2026-02-02","C010","West","Mumbai","Fashion","Women's Kurti",2,899,450,0.05],
        [5012,"2026-02-05","C002","North","Delhi","Electronics","Smart Watch",1,3500,2400,0.10],
        [5013,"2026-02-08","C011","South","Chennai","Home & Kitchen","Storage Box",5,299,130,0.00],
        [5014,"2026-02-11","C012","East","Bhubaneswar","Fashion","Men's T-Shirt",2,499,250,0.05],
        [5015,"2026-02-15","C013","West","Pune","Electronics","Wireless Mouse",2,650,390,0.00],
        [5016,"2026-02-18","C014","North","Jaipur","Home & Kitchen","Mixer Grinder",1,3200,2300,0.05],
        [5017,"2026-02-21","C015","South","Bengaluru","Fashion","Jeans",1,1499,800,0.10],
        [5018,"2026-02-25","C016","West","Mumbai","Electronics","Headphones",2,1800,1100,0.05],
        [5019,"2026-03-01","C017","East","Kolkata","Home & Kitchen","Cookware Set",1,2400,1600,0.00],
        [5020,"2026-03-04","C001","South","Chennai","Electronics","Smart Watch",1,3500,2400,0.05],
        [5021,"2026-03-07","C018","North","Delhi","Fashion","Men's T-Shirt",4,499,250,0.10],
        [5022,"2026-03-10","C019","West","Pune","Home & Kitchen","Water Bottle",6,350,150,0.00],
        [5023,"2026-03-14","C020","South","Hyderabad","Electronics","Keyboard",2,1200,720,0.05],
        [5024,"2026-03-18","C021","East","Bhubaneswar","Fashion","Jeans",2,1499,800,0.05],
        [5025,"2026-03-22","C022","North","Jaipur","Electronics","USB-C Charger",4,799,420,0.00],
        [5026,"2026-04-02","C023","South","Chennai","Home & Kitchen","Mixer Grinder",1,3200,2300,0.05],
        [5027,"2026-04-05","C024","West","Mumbai","Fashion","Women's Kurti",3,899,450,0.10],
        [5028,"2026-04-09","C025","East","Kolkata","Electronics","Headphones",1,1800,1100,0.00],
        [5029,"2026-04-13","C026","North","Delhi","Home & Kitchen","Storage Box",4,299,130,0.05],
        [5030,"2026-04-18","C027","South","Bengaluru","Electronics","Wireless Mouse",3,650,390,0.00],
        [5031,"2026-05-03","C028","West","Pune","Fashion","Jeans",2,1499,800,0.05],
        [5032,"2026-05-07","C029","South","Chennai","Electronics","Smart Watch",1,3500,2400,0.10],
        [5033,"2026-05-11","C030","North","Jaipur","Home & Kitchen","Cookware Set",2,2400,1600,0.05],
        [5034,"2026-05-15","C031","East","Bhubaneswar","Fashion","Men's T-Shirt",3,499,250,0.00],
        [5035,"2026-05-20","C032","West","Mumbai","Electronics","Keyboard",2,1200,720,0.05],
        [5036,"2026-05-25","C033","South","Hyderabad","Home & Kitchen","Water Bottle",5,350,150,0.00],
        [5037,"2026-06-02","C034","North","Delhi","Electronics","Headphones",2,1800,1100,0.10],
        [5038,"2026-06-06","C035","South","Chennai","Fashion","Women's Kurti",2,899,450,0.05],
        [5039,"2026-06-12","C036","West","Pune","Home & Kitchen","Storage Box",8,299,130,0.00],
        [5040,"2026-06-19","C037","East","Kolkata","Electronics","USB-C Charger",5,799,420,0.05],
    ]
    return pd.DataFrame(rows, columns=REQUIRED_COLUMNS)

# -------------------- LOAD DATA --------------------
st.sidebar.header("📂 Data")
uploaded = st.sidebar.file_uploader("Upload sales CSV", type=["csv"])
if uploaded:
    source_df = pd.read_csv(uploaded)
    source_label = "Uploaded dataset"
else:
    source_df = load_demo_data()
    source_label = "Built-in sample dataset"

st.sidebar.caption(f"Source: {source_label}")
source_df.columns = (
    source_df.columns.astype(str).str.strip().str.lower().str.replace(" ", "_")
)

missing_cols = [c for c in REQUIRED_COLUMNS if c not in source_df.columns]
if missing_cols:
    st.error(
        "Missing required columns: " + ", ".join(missing_cols)
        + ". Check the sample CSV column names and try again."
    )
    st.stop()

df = source_df[REQUIRED_COLUMNS].copy()
rows_before = len(df)

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
for col in ["quantity", "unit_price", "unit_cost", "discount"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

text_cols = ["order_id", "customer_id", "region", "city", "category", "product"]
for col in text_cols:
    df[col] = df[col].astype("string").str.strip()

df = df.dropna(subset=REQUIRED_COLUMNS)
df = df[
    (df["quantity"] > 0)
    & (df["unit_price"] >= 0)
    & (df["unit_cost"] >= 0)
    & (df["discount"].between(0, 1))
].copy()

if df.empty:
    st.error("No valid records found after data cleaning.")
    st.stop()

# Business calculations:
# Gross sales = quantity * unit price
# Net sales = gross sales after discount
# Profit = net sales - quantity * unit cost
df["gross_sales"] = df["quantity"] * df["unit_price"]
df["discount_amount"] = df["gross_sales"] * df["discount"]
df["revenue"] = df["gross_sales"] - df["discount_amount"]
df["cost"] = df["quantity"] * df["unit_cost"]
df["profit"] = df["revenue"] - df["cost"]
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# -------------------- FILTERS --------------------
st.sidebar.header("🔎 Filters")
date_min, date_max = df["order_date"].min().date(), df["order_date"].max().date()
date_choice = st.sidebar.date_input(
    "Order date range", value=(date_min, date_max),
    min_value=date_min, max_value=date_max
)
if isinstance(date_choice, (tuple, list)) and len(date_choice) == 2:
    start_date, end_date = date_choice
else:
    start_date, end_date = date_min, date_max

def options_for(column):
    return sorted(df[column].dropna().astype(str).unique().tolist())

regions = st.sidebar.multiselect("Region", options_for("region"), default=options_for("region"))
categories = st.sidebar.multiselect("Category", options_for("category"), default=options_for("category"))
cities = st.sidebar.multiselect("City", options_for("city"), default=options_for("city"))

filtered = df[
    df["order_date"].dt.date.between(start_date, end_date)
    & df["region"].isin(regions)
    & df["category"].isin(categories)
    & df["city"].isin(cities)
].copy()

if filtered.empty:
    st.warning("No sales records match these filters. Please change your selection.")
    st.stop()

# -------------------- KPIs --------------------
orders = filtered["order_id"].nunique()
customers = filtered["customer_id"].nunique()
revenue = filtered["revenue"].sum()
profit = filtered["profit"].sum()
units = filtered["quantity"].sum()
aov = revenue / orders if orders else 0
margin = (profit / revenue * 100) if revenue else 0

st.subheader("📌 Business Overview")
k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("Net Revenue", f"₹{revenue:,.0f}")
k2.metric("Profit", f"₹{profit:,.0f}")
k3.metric("Orders", f"{orders:,}")
k4.metric("Customers", f"{customers:,}")
k5.metric("Units Sold", f"{units:,.0f}")
k6.metric("Profit Margin", f"{margin:.1f}%")
st.caption(f"Average order value: ₹{aov:,.2f}  |  Records displayed: {len(filtered):,}")

st.divider()

# -------------------- SALES TRENDS --------------------
st.subheader("📈 Sales Performance")
c1, c2 = st.columns(2)

with c1:
    monthly = filtered.groupby("month", as_index=False).agg(
        revenue=("revenue", "sum"), profit=("profit", "sum")
    )
    monthly_long = monthly.melt(
        id_vars="month", value_vars=["revenue", "profit"],
        var_name="metric", value_name="amount"
    )
    fig = px.line(
        monthly_long, x="month", y="amount", color="metric", markers=True,
        title="Monthly Revenue and Profit",
        labels={"month": "Month", "amount": "Amount (₹)", "metric": "Metric"}
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:
    region_sales = filtered.groupby("region", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    fig = px.bar(
        region_sales, x="region", y="revenue", color="region",
        title="Revenue by Region",
        labels={"region": "Region", "revenue": "Net Revenue (₹)"}
    )
    st.plotly_chart(fig, use_container_width=True)

# -------------------- PRODUCT & CATEGORY --------------------
st.subheader("🛒 Product and Category Analysis")
c1, c2 = st.columns(2)

with c1:
    category_sales = filtered.groupby("category", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    fig = px.pie(
        category_sales, names="category", values="revenue", hole=0.45,
        title="Revenue Share by Category"
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:
    product_sales = filtered.groupby("product", as_index=False).agg(
        revenue=("revenue", "sum"), units=("quantity", "sum")
    ).sort_values("revenue", ascending=False).head(10)
    fig = px.bar(
        product_sales, x="revenue", y="product", orientation="h",
        title="Top 10 Products by Revenue",
        labels={"revenue": "Net Revenue (₹)", "product": "Product"}
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)

# -------------------- CUSTOMER & ORDER ANALYSIS --------------------
st.subheader("👥 Customer and Order Analysis")
c1, c2 = st.columns(2)

with c1:
    customer_sales = filtered.groupby("customer_id", as_index=False)["revenue"].sum()
    fig = px.histogram(
        customer_sales, x="revenue", nbins=10,
        title="Customer Revenue Distribution",
        labels={"revenue": "Revenue per Customer (₹)", "count": "Customers"}
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:
    city_sales = filtered.groupby("city", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
    fig = px.bar(
        city_sales, x="city", y="revenue",
        title="Revenue by City",
        labels={"city": "City", "revenue": "Net Revenue (₹)"}
    )
    st.plotly_chart(fig, use_container_width=True)

# -------------------- PERFORMANCE TABLE --------------------
st.subheader("🏆 Product Performance Table")
summary = filtered.groupby(["category", "product"], as_index=False).agg(
    units_sold=("quantity", "sum"),
    orders=("order_id", "nunique"),
    revenue=("revenue", "sum"),
    profit=("profit", "sum")
).sort_values("revenue", ascending=False)
st.dataframe(
    summary.style.format({
        "units_sold": "{:,.0f}", "orders": "{:,.0f}",
        "revenue": "₹{:,.2f}", "profit": "₹{:,.2f}"
    }),
    use_container_width=True, hide_index=True
)

# -------------------- AUTOMATED INSIGHTS --------------------
st.subheader("💡 Key Business Insights")
top_region = region_sales.iloc[0]
top_category = category_sales.iloc[0]
top_product = product_sales.iloc[0]
i1, i2, i3 = st.columns(3)
i1.info(f"**Highest revenue region**\n\n{top_region['region']} — ₹{top_region['revenue']:,.0f}")
i2.info(f"**Top category**\n\n{top_category['category']} — ₹{top_category['revenue']:,.0f}")
i3.info(f"**Top product**\n\n{top_product['product']} — ₹{top_product['revenue']:,.0f}")

# -------------------- DATA QUALITY / DOWNLOAD --------------------
with st.expander("🧹 Data quality report"):
    st.write(f"Rows before cleaning: **{rows_before:,}**")
    st.write(f"Rows after cleaning: **{len(df):,}**")
    st.write(f"Rows excluded: **{rows_before - len(df):,}**")
    st.write("Remaining missing values:")
    st.dataframe(df.isna().sum().rename("missing_values"), use_container_width=True)

with st.expander("📄 View filtered transaction data"):
    st.dataframe(
        filtered.sort_values("order_date", ascending=False),
        use_container_width=True, hide_index=True
    )
    st.download_button(
        "Download filtered records as CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_retail_sales.csv",
        mime="text/csv"
    )

st.caption(
    "Demo data is fictional and intended for learning. "
    "For real business reporting, validate metric definitions and use an authorized dataset."
)
