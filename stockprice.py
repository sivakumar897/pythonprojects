import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Get stock name from user
stock = input("Enter stock symbol (e.g., AAPL, TSLA): ")

# Download stock data
data = yf.download(stock, start="2023-01-01", end="2024-01-01")

# Show first few rows
print("\nStock Data:")
print(data.head())

# Calculate moving average
data["MA20"] = data["Close"].rolling(window=20).mean()

# Plot stock price
plt.figure(figsize=(10,5))
plt.plot(data["Close"], label="Closing Price")
plt.plot(data["MA20"], label="20-Day Moving Average")
plt.title(f"{stock} Stock Price Analysis")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()

plt.show()