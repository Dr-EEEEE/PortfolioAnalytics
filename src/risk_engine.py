import pandas as pd
import numpy as np
import os


def calculate_risk_metrics(target_ticker='BRK.B'):
    """
    Calculates key financial risk and performance metrics for the target asset and benchmark.
    Metrics include Annualized Return, Volatility, Maximum Drawdown, and risk-adjusted
    performance ratios (Sharpe, Sortino, and Calmar).
    """
    path = "../data/portfolio_dna.csv"
    if not os.path.exists(path):
        return

    df = pd.read_csv(path, index_col=0)

    # Standardize column names to dot notation
    df.columns = [str(c).replace('-', '.') for c in df.columns]

    results = {}
    for ticker in [target_ticker, 'SPY']:
        if ticker not in df.columns:
            continue

        prices = df[ticker].dropna()
        daily_ret = prices.pct_change().dropna()

        # Calculate annualized returns based on a 252-day trading year
        total_ret = (prices.iloc[-1] / prices.iloc[0]) - 1
        n_years = len(prices) / 252
        ann_ret = (1 + total_ret) ** (1 / n_years) - 1

        # Calculate Maximum Drawdown
        cum_ret = (1 + daily_ret).cumprod()
        peak = cum_ret.expanding(min_periods=1).max()
        max_dd = ((cum_ret / peak) - 1).min()

        # Calculate Risk-Adjusted Ratios
        ann_vol = daily_ret.std() * np.sqrt(252)
        sharpe = ann_ret / ann_vol

        # Sortino Ratio uses downside deviation specifically
        downside_std = daily_ret[daily_ret < 0].std() * np.sqrt(252)
        sortino = ann_ret / downside_std

        # Calmar Ratio measures return relative to maximum drawdown
        calmar = ann_ret / abs(max_dd) if max_dd != 0 else 0

        results[ticker] = {
            'Ret': ann_ret,
            'Vol': ann_vol,
            'DD': max_dd,
            'Sharpe': sharpe,
            'Sortino': sortino,
            'Calmar': calmar
        }

    # Export metrics summary for use in the final report
    os.makedirs('../data', exist_ok=True)
    pd.DataFrame(results).to_csv('../data/risk_summary.csv')

    print(f"Risk Metrics calculation complete for {target_ticker} and SPY.")