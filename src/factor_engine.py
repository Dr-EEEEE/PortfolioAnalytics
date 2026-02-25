import pandas as pd
import os


def run_factor_analysis(target_ticker='BRK.B'):
    """
    Performs correlation analysis between the target asset and specified factor benchmarks.
    Calculates the Pearson correlation coefficient based on daily percentage returns.
    """
    path = "../data/portfolio_dna.csv"
    if not os.path.exists(path):
        return

    # Load historical price data and compute daily returns
    df = pd.read_csv(path, index_col=0)
    returns = df.pct_change().dropna()

    # Isolate correlation of the target asset against all other assets in the dataset
    correlations = returns.corr()[target_ticker]

    # Export results to the data directory for reporting
    os.makedirs('../data', exist_ok=True)
    correlations.to_csv('../data/factor_results.csv')

    print(f"Factor Analysis Complete: Correlation DNA calculated for {target_ticker}.")