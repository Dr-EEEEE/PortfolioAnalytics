from fpdf import FPDF
from fpdf.enums import XPos, YPos
import pandas as pd
import os


def add_custom_header(pdf, title_text="Fund Performance Report"):
    """
    Utility function to apply a consistent header style across multiple PDF pages.
    """
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, title_text, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(2)


def generate_pdf_report(target_ticker='BRK.B'):
    """
    Generates a comprehensive two-page financial report in PDF format.
    Includes performance charts, monthly returns tables, risk metrics,
    and factor correlation analysis.
    """
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=10)

    # --- Page 1: Performance and Risk Metrics ---
    pdf.add_page()
    add_custom_header(pdf)

    # Performance Chart Section
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, f"Cumulative Performance: {target_ticker} vs. SPY", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    chart_path = "../reports/growth_comparison.png"
    if os.path.exists(chart_path):
        pdf.image(chart_path, x=22, w=165)
    pdf.ln(2)

    # Monthly Returns Table Section
    monthly_path = "../data/monthly_returns.csv"
    if os.path.exists(monthly_path):
        m_df = pd.read_csv(monthly_path)
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 8, f"Monthly Returns: {target_ticker}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        pdf.set_font("Helvetica", "B", 11)
        year_w, month_w = 20, (pdf.epw - 20) / 12
        pdf.set_fill_color(220, 220, 220)

        # Table Headers
        for col in m_df.columns:
            pdf.cell(year_w if col == 'Year' else month_w, 9, str(col), border=1, align="C", fill=True)
        pdf.ln()

        # Table Body
        for _, row in m_df.iterrows():
            for i, val in enumerate(row):
                txt = "" if pd.isna(val) else (str(int(val)) if i == 0 else f"{float(val):.1%}")
                pdf.cell(year_w if i == 0 else month_w, 8, txt, border=1, align="C")
            pdf.ln()
    pdf.ln(6)

    # Risk Profile Analysis Table Section
    risk_path = "../data/risk_summary.csv"
    if os.path.exists(risk_path):
        risk_df = pd.read_csv(risk_path, index_col=0)
        risk_df.columns = [str(c).replace('-', '.') for c in risk_df.columns]

        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 8, "Risk Profile Analysis", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        w_met, w_val = 75, 45
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_fill_color(220, 220, 220)

        # Table Headers
        pdf.cell(w_met, 10, "Metric", border=1, fill=True)
        pdf.cell(w_val, 10, target_ticker, border=1, align="C", fill=True)
        pdf.cell(w_val, 10, "SPY", border=1, align="C", fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        metrics_map = [
            ("Annualized Return", "Ret", "pct"),
            ("Annualized Volatility", "Vol", "pct"),
            ("Maximum Drawdown", "DD", "pct"),
            ("Sharpe Ratio", "Sharpe", "num"),
            ("Sortino Ratio", "Sortino", "num"),
            ("Calmar Ratio", "Calmar", "num")
        ]

        for label, key, fmt in metrics_map:
            pdf.cell(w_met, 9, label, border=1)
            for t in [target_ticker, 'SPY']:
                val = risk_df.loc[key, t] if t in risk_df.columns else 0
                txt = f"{val:.1%}" if fmt == "pct" else f"{val:.2f}"
                pdf.cell(w_val, 9, txt, border=1, align="C",
                         new_x=XPos.RIGHT if t == target_ticker else XPos.LMARGIN,
                         new_y=YPos.TOP if t == target_ticker else YPos.NEXT)

    # --- Page 2: Factor Correlation Analysis ---
    pdf.add_page()
    add_custom_header(pdf)

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 10, "Multi-Asset Correlation Analysis", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    corr_chart_path = "../reports/brk_factor_analysis.png"
    if os.path.exists(corr_chart_path):
        pdf.image(corr_chart_path, x=20, w=170)
    pdf.ln(6)

    # Factor Correlation Details Table
    corr_data_path = "../data/factor_results.csv"
    if os.path.exists(corr_data_path):
        sym_w, desc_w, corr_w = 30, 110, 35
        start_x = (pdf.w - (sym_w + desc_w + corr_w)) / 2

        pdf.set_x(start_x)
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_fill_color(220, 220, 220)
        pdf.cell(sym_w, 10, "Symbol", border=1, align="C", fill=True)
        pdf.cell(desc_w, 10, "Factor Representation", border=1, align="C", fill=True)
        pdf.cell(corr_w, 10, "Correlation", border=1, align="C", fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        decoder = {
            'SPY': 'S&P 500', 'VTV': 'Value Factor', 'VUG': 'Growth Factor',
            'QUAL': 'Quality Factor', 'MTUM': 'Momentum Factor', 'IWM': 'Small Cap Factor',
            'USMV': 'Low Volatility Factor', 'TLT': 'Long-Term Bonds', 'GLD': 'Gold',
            'DBMF': 'iMGP DBi Managed Futures Strategy', 'QAI': 'IQ Hedge Multi-Strategy Tracker'
        }

        corr_results = pd.read_csv(corr_data_path, index_col=0)
        corr_results.index = [str(i).replace('-', '.') for i in corr_results.index]

        for sym, desc in decoder.items():
            if sym in corr_results.index:
                pdf.set_x(start_x)
                val = corr_results.loc[sym].values[0]
                pdf.cell(sym_w, 9, sym, border=1, align="C")
                pdf.cell(desc_w, 9, f" {desc}", border=1)
                pdf.cell(corr_w, 9, f"{val:.2f}", border=1, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Final Output
    pdf.output("../reports/final_strategy_report.pdf")