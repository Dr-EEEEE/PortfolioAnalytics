import yfinance as yf
import pandas as pd
import os


def download_data(target='BRK.B', factors=None):
    """
    Downloads historical daily closing prices for a target asset and factor benchmarks.
    Standardizes ticker symbols to dot notation for consistent internal processing.
    """
    # Convert dot notation to hyphen notation for Yahoo Finance compatibility
    yf_target = target.replace('.', '-')
    all_tickers = [yf_target] + (factors if factors else [])

    print(f"Downloading: {', '.join(all_tickers)}")
    data = yf.download(all_tickers, period="5y", interval="1d")['Close']

    # Standardize column names to dot notation (e.g., BRK-B becomes BRK.B)
    data.columns = [str(c).replace('-', '.') for c in data.columns]

    # Remove missing values and ensure the target data directory exists
    df = data.dropna()
    os.makedirs('../data', exist_ok=True)
    df.to_csv('../data/portfolio_dna.csv')

    print("Success: Data saved with standardized notation.")
    return df