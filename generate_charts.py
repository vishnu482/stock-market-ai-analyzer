import yfinance as yf
import matplotlib.pyplot as plt
import os
import random

# Create folders if not exist
folders = ["dataset/buy", "dataset/wait", "dataset/sell"]
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Sample stock tickers
tickers = ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN"]

for folder in folders:
    for i in range(5):  # 5 images per category
        ticker = random.choice(tickers)
        data = yf.download(ticker, period="1mo", interval="1d")
        plt.figure(figsize=(4,3))
        plt.plot(data["Close"])
        plt.title(f"{ticker} - {folder.split('/')[-1].upper()}")
        plt.xticks([])
        plt.yticks([])
        
        filepath = f"{folder}/chart_{i}.png"
        plt.savefig(filepath)
        plt.close()
        
print("Sample charts generated!")