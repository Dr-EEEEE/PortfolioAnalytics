import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import os


def create_performance_chart(target_ticker='BRK.B'):
    """
    Generates a cumulative growth chart comparing the target asset to the S&P 500.
    Calculates the growth of a hypothetical $100 investment over the sample period.
    """
    path = "../data/portfolio_dna.csv"
    if not os.path.exists(path):
        return

    df = pd.read_csv(path, index_col=0)

    # Ensure consistent ticker notation and datetime formatting
    df.columns = [str(c).replace('-', '.') for c in df.columns]
    df.index = pd.to_datetime(df.index)

    # Calculate Growth of $100
    subset = df[[target_ticker, 'SPY']].dropna()
    chart_df = (subset / subset.iloc[0]) * 100

    fig, ax = plt.subplots(figsize=(10, 6))

    # Plot target asset and benchmark
    ax.plot(chart_df[target_ticker], label=f"{target_ticker} (Berkshire Hathaway)", color='#000080', lw=3, zorder=3)
    ax.plot(chart_df['SPY'], label="SPY (S&P 500)", color='#FF0000', lw=2.5, zorder=2)
    ax.fill_between(chart_df.index, chart_df[target_ticker], color='#000080', alpha=0.08)

    # Configure legend and axis labels
    plt.legend(frameon=True, loc='upper left', framealpha=0.8,
               prop={'weight': 'bold', 'size': 14})

    ax.set_ylabel("Growth of $100", fontsize=14, fontweight='bold')
    plt.xticks(fontsize=12, fontweight='bold')
    plt.yticks(fontsize=12, fontweight='bold')
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))

    # Visual refinement
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    os.makedirs('../reports', exist_ok=True)
    plt.savefig('../reports/growth_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()


def create_correlation_chart(target_ticker='BRK.B'):
    """
    Generates a horizontal bar chart visualizing the correlation coefficients
    between the target asset and various market factors.
    """
    path = "../data/factor_results.csv"
    if not os.path.exists(path):
        return

    data = pd.read_csv(path, index_col=0)
    data.index = [str(i).replace('-', '.') for i in data.index]

    # Prepare data by removing the target self-correlation and sorting results
    chart_data = data.drop(target_ticker, errors='ignore').sort_values(by=data.columns[0])

    plt.figure(figsize=(10, 7))
    chart_data.iloc[:, 0].plot(kind='barh', color='#376092', edgecolor='none')

    plt.xlabel("Correlation", fontsize=14, fontweight='bold')
    plt.xticks(fontsize=12, fontweight='bold')
    plt.yticks(fontsize=12, fontweight='bold')

    # Add reference line and clean aesthetic
    plt.axvline(0, color='black', lw=0.8)
    plt.gca().spines['top'].set_visible(False)
    plt.gca().spines['right'].set_visible(False)
    plt.gca().xaxis.grid(True, linestyle=':', alpha=0.4)

    plt.tight_layout()
    plt.savefig('../reports/brk_factor_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()