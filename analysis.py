import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("nse_stock.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# Clean Volume (remove M and K)
df["Vol."] = df["Vol."].str.replace("M", "")
df["Vol."] = df["Vol."].str.replace("K", "")
df["Vol."] = pd.to_numeric(df["Vol."], errors="coerce")

# Clean Change %
df["Change %"] = df["Change %"].str.replace("%", "")
df["Change %"] = pd.to_numeric(df["Change %"], errors="coerce")

# Basic Info
print("Dataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

print("\nHighest Closing Price:")
print(df["Close"].max())

print("\nLowest Closing Price:")
print(df["Close"].min())

# Plot closing price trend
plt.figure()
plt.plot(df["Date"], df["Close"])
plt.title("Closing Price Over Time")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
