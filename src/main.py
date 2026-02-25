import data_engine
import factor_engine
import risk_engine
import visualizer
import report_engine

def main():
    """
    Orchestrates the end-to-end Portfolio Analytics pipeline.
    Coordinates data acquisition, factor analysis, risk calculation,
    data visualization, and automated PDF report generation.
    """
    # Target asset standardized to dot notation
    ticker = 'BRK.B'

    # Benchmark and factor ETFs representing various asset classes and styles
    factors = [
        'SPY', 'VTV', 'VUG', 'QUAL', 'MTUM',
        'IWM', 'USMV', 'TLT', 'GLD', 'DBMF', 'QAI'
    ]

    print("--- Starting Fund Performance Analytics Pipeline ---")

    # Execution Step 1: Data Acquisition and Standardization
    print("Step 1: Downloading Market Data...")
    data_engine.download_data(target=ticker, factors=factors)

    # Execution Step 2: Factor Exposure and Correlation Analysis
    print("Step 2: Analyzing Factor Exposure...")
    factor_engine.run_factor_analysis(target_ticker=ticker)

    # Execution Step 3: Performance and Risk Metric Computation
    print("Step 3: Calculating Risk & Performance Metrics...")
    risk_engine.calculate_risk_metrics(target_ticker=ticker)

    # Execution Step 4: Data Visualization and Chart Generation
    print("Step 4: Generating Charts...")
    visualizer.create_performance_chart(target_ticker=ticker)
    visualizer.create_correlation_chart(target_ticker=ticker)

    # Execution Step 5: Final PDF Compilation
    print("Step 5: Compiling PDF Report...")
    report_engine.generate_pdf_report(target_ticker=ticker)

    print(f"--- Pipeline Complete: Report generated in /reports/final_strategy_report.pdf ---")

if __name__ == "__main__":
    main()