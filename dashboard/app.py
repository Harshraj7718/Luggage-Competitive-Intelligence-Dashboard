import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Luggage Dashboard", layout="wide")

st.title(" Luggage Competitive Intelligence Dashboard")

df = pd.read_csv("../data/processed/brand_metrics.csv")

# Sidebar filter
brand = st.sidebar.selectbox("Select Brand", ["All"] + list(df["brand"].unique()))

if brand != "All":
    df = df[df["brand"] == brand]

# Price Chart
st.subheader("Average Price by Brand")
fig = px.bar(df, x="brand", y="price")
st.plotly_chart(fig, use_container_width=True)

# Sentiment Chart
st.subheader("Sentiment Score")
fig2 = px.bar(df, x="brand", y="sentiment")
st.plotly_chart(fig2, use_container_width=True)

# Table
st.subheader("Brand Comparison Table")
st.dataframe(df)

# Insights
st.subheader("Insights")

top_brand = df.loc[df["sentiment"].idxmax()]["brand"]
st.write(f" {top_brand} has the highest customer satisfaction")