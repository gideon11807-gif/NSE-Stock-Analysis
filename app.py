import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 Nairobi Securities Exchange Stock Analysis")

# Load data
df = pd.read_csv("nse_stock.csv")
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# Clean Volume
df["Vol."] = df["Vol."].str.replace("M", "")
df["Vol."] = df["Vol."].str.replace("K", "")
df["Vol."] = pd.to_numeric(df["Vol."], errors="coerce")

# Clean Change %
df["Change %"] = df["Change %"].str.replace("%", "")
df["Change %"] = pd.to_numeric(df["Change %"], errors="coerce")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Summary Statistics")
st.write(df.describe())

st.subheader("Closing Price Trend")

fig = plt.figure()
plt.plot(df["Date"], df["Close"])
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("Highest and Lowest Prices")

col1, col2 = st.columns(2)

col1.metric("Highest Close", df["Close"].max())
col2.metric("Lowest Close", df["Close"].min())
