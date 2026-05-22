#!/usr/bin/env python3
"""
NSE Earnings Analyzer
Fetches recent quarterly earnings data for NSE stocks and generates comprehensive analysis
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import pytz
import warnings
warnings.filterwarnings('ignore')

class NSEEarningsAnalyzer:
    def __init__(self):
        # Major NSE stocks to analyze (add more as needed)
        self.nse_stocks = [
            'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'ICICIBANK.NS',
            'HINDUNILVR.NS', 'SBIN.NS', 'BHARTIARTL.NS', 'ITC.NS', 'KOTAKBANK.NS',
            'LT.NS', 'AXISBANK.NS', 'ASIANPAINT.NS', 'MARUTI.NS', 'TITAN.NS',
            'SUNPHARMA.NS', 'WIPRO.NS', 'ULTRACEMCO.NS', 'NESTLEIND.NS', 'BAJFINANCE.NS',
            'HCLTECH.NS', 'TECHM.NS', 'POWERGRID.NS', 'NTPC.NS', 'ONGC.NS',
            'TATAMOTORS.NS', 'TATASTEEL.NS', 'ADANIPORTS.NS', 'JSWSTEEL.NS', 'HINDALCO.NS'
        ]
        self.earnings_data = {}

    def fetch_recent_earnings(self, days_back=90):
        """Fetch stocks that reported earnings in the last N days"""
        print(f"Fetching earnings data for {len(self.nse_stocks)} NSE stocks...")
        cutoff_date = datetime.now(pytz.UTC) - timedelta(days=days_back)

        stocks_with_earnings = []

        for ticker in self.nse_stocks:
            try:
                print(f"Processing {ticker}...", end=" ")
                stock = yf.Ticker(ticker)

                # Get earnings dates and financial data
                earnings_dates = stock.earnings_dates
                quarterly_financials = stock.quarterly_financials
                quarterly_earnings = stock.quarterly_earnings

                if earnings_dates is not None and not earnings_dates.empty:
                    # Get the most recent earnings date
                    latest_earnings_date = earnings_dates.index[0]

                    if latest_earnings_date >= cutoff_date:
                        print("✓ Recent earnings found")
                        stocks_with_earnings.append({
                            'ticker': ticker,
                            'name': stock.info.get('longName', ticker),
                            'earnings_date': latest_earnings_date,
                            'stock_obj': stock,
                            'earnings_dates': earnings_dates,
                            'quarterly_financials': quarterly_financials,
                            'quarterly_earnings': quarterly_earnings
                        })
                    else:
                        print("✗ No recent earnings")
                else:
                    print("✗ No earnings data available")

            except Exception as e:
                print(f"✗ Error: {str(e)[:50]}")
                continue

        return stocks_with_earnings

    def analyze_earnings(self, stock_data):
        """Perform comprehensive earnings analysis"""
        ticker = stock_data['ticker']
        stock = stock_data['stock_obj']

        analysis = {
            'Stock': stock_data['name'],
            'Ticker': ticker,
            'Earnings Date': stock_data['earnings_date'].strftime('%Y-%m-%d'),
        }

        try:
            info = stock.info

            # Basic Info
            analysis['Sector'] = info.get('sector', 'N/A')
            analysis['Industry'] = info.get('industry', 'N/A')
            analysis['Market Cap (Cr)'] = round(info.get('marketCap', 0) / 10000000, 2)
            analysis['Current Price'] = info.get('currentPrice', 'N/A')

            # Earnings Analysis
            quarterly_earnings = stock_data['quarterly_earnings']
            if quarterly_earnings is not None and not quarterly_earnings.empty:
                latest_quarter = quarterly_earnings.iloc[0]
                prev_quarter = quarterly_earnings.iloc[1] if len(quarterly_earnings) > 1 else None
                yoy_quarter = quarterly_earnings.iloc[4] if len(quarterly_earnings) > 4 else None

                analysis['Latest Revenue'] = latest_quarter.get('Revenue', 'N/A')
                analysis['Latest Earnings'] = latest_quarter.get('Earnings', 'N/A')

                # QoQ Growth
                if prev_quarter is not None:
                    try:
                        rev_growth = ((latest_quarter.get('Revenue', 0) - prev_quarter.get('Revenue', 0)) /
                                    prev_quarter.get('Revenue', 1) * 100)
                        earn_growth = ((latest_quarter.get('Earnings', 0) - prev_quarter.get('Earnings', 0)) /
                                     prev_quarter.get('Earnings', 1) * 100)
                        analysis['Revenue Growth QoQ (%)'] = round(rev_growth, 2)
                        analysis['Earnings Growth QoQ (%)'] = round(earn_growth, 2)
                    except:
                        analysis['Revenue Growth QoQ (%)'] = 'N/A'
                        analysis['Earnings Growth QoQ (%)'] = 'N/A'

                # YoY Growth
                if yoy_quarter is not None:
                    try:
                        rev_growth_yoy = ((latest_quarter.get('Revenue', 0) - yoy_quarter.get('Revenue', 0)) /
                                        yoy_quarter.get('Revenue', 1) * 100)
                        earn_growth_yoy = ((latest_quarter.get('Earnings', 0) - yoy_quarter.get('Earnings', 0)) /
                                         yoy_quarter.get('Earnings', 1) * 100)
                        analysis['Revenue Growth YoY (%)'] = round(rev_growth_yoy, 2)
                        analysis['Earnings Growth YoY (%)'] = round(earn_growth_yoy, 2)
                    except:
                        analysis['Revenue Growth YoY (%)'] = 'N/A'
                        analysis['Earnings Growth YoY (%)'] = 'N/A'

            # Valuation Metrics
            analysis['P/E Ratio'] = round(info.get('trailingPE', 0), 2) if info.get('trailingPE') else 'N/A'
            analysis['Forward P/E'] = round(info.get('forwardPE', 0), 2) if info.get('forwardPE') else 'N/A'
            analysis['P/B Ratio'] = round(info.get('priceToBook', 0), 2) if info.get('priceToBook') else 'N/A'
            analysis['PEG Ratio'] = round(info.get('pegRatio', 0), 2) if info.get('pegRatio') else 'N/A'

            # Profitability
            analysis['Profit Margin (%)'] = round(info.get('profitMargins', 0) * 100, 2) if info.get('profitMargins') else 'N/A'
            analysis['Operating Margin (%)'] = round(info.get('operatingMargins', 0) * 100, 2) if info.get('operatingMargins') else 'N/A'
            analysis['ROE (%)'] = round(info.get('returnOnEquity', 0) * 100, 2) if info.get('returnOnEquity') else 'N/A'
            analysis['ROA (%)'] = round(info.get('returnOnAssets', 0) * 100, 2) if info.get('returnOnAssets') else 'N/A'

            # Analyst Recommendations
            analysis['Target Price'] = info.get('targetMeanPrice', 'N/A')
            analysis['Recommendation'] = info.get('recommendationKey', 'N/A').upper() if info.get('recommendationKey') else 'N/A'

            # Price Performance (post-earnings)
            hist = stock.history(period='1mo')
            if not hist.empty:
                earnings_date = stock_data['earnings_date']
                # Find price around earnings date
                closest_date = min(hist.index, key=lambda x: abs(x - earnings_date))
                earnings_price = hist.loc[closest_date, 'Close']
                current_price = hist['Close'].iloc[-1]
                price_change = ((current_price - earnings_price) / earnings_price) * 100
                analysis['Price Change Post-Earnings (%)'] = round(price_change, 2)

            # Earnings Surprise
            earnings_dates_df = stock_data['earnings_dates']
            if not earnings_dates_df.empty and 'Reported EPS' in earnings_dates_df.columns:
                latest = earnings_dates_df.iloc[0]
                if pd.notna(latest.get('Reported EPS')) and pd.notna(latest.get('EPS Estimate')):
                    surprise = ((latest['Reported EPS'] - latest['EPS Estimate']) /
                              abs(latest['EPS Estimate'])) * 100
                    analysis['EPS Surprise (%)'] = round(surprise, 2)
                    analysis['Reported EPS'] = latest['Reported EPS']
                    analysis['Expected EPS'] = latest['EPS Estimate']

            # Financial Health
            analysis['Debt to Equity'] = round(info.get('debtToEquity', 0), 2) if info.get('debtToEquity') else 'N/A'
            analysis['Current Ratio'] = round(info.get('currentRatio', 0), 2) if info.get('currentRatio') else 'N/A'
            analysis['Quick Ratio'] = round(info.get('quickRatio', 0), 2) if info.get('quickRatio') else 'N/A'

        except Exception as e:
            print(f"Error analyzing {ticker}: {e}")

        return analysis

    def generate_excel_report(self, stocks_data, filename='NSE_Earnings_Analysis.xlsx'):
        """Generate Excel file with separate sheets for each stock"""
        print(f"\nGenerating Excel report with {len(stocks_data)} stocks...")

        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Summary sheet
            summary_data = []
            all_analyses = []

            for stock_data in stocks_data:
                analysis = self.analyze_earnings(stock_data)
                all_analyses.append(analysis)

                summary_data.append({
                    'Stock': analysis['Stock'],
                    'Ticker': analysis['Ticker'],
                    'Earnings Date': analysis['Earnings Date'],
                    'Sector': analysis['Sector'],
                    'Price Change Post-Earnings (%)': analysis.get('Price Change Post-Earnings (%)', 'N/A'),
                    'EPS Surprise (%)': analysis.get('EPS Surprise (%)', 'N/A'),
                    'Revenue Growth YoY (%)': analysis.get('Revenue Growth YoY (%)', 'N/A'),
                    'Recommendation': analysis.get('Recommendation', 'N/A')
                })

            # Write summary sheet
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)

            # Write individual stock sheets
            for analysis in all_analyses:
                sheet_name = analysis['Ticker'].replace('.NS', '')[:31]  # Excel sheet name limit
                df = pd.DataFrame([analysis]).T
                df.columns = ['Value']
                df.index.name = 'Metric'
                df.to_excel(writer, sheet_name=sheet_name)

            # Write detailed comparison sheet
            comparison_df = pd.DataFrame(all_analyses)
            comparison_df.to_excel(writer, sheet_name='Detailed_Comparison', index=False)

        print(f"✓ Report saved as {filename}")
        return filename

def main():
    analyzer = NSEEarningsAnalyzer()

    print("=" * 70)
    print("NSE EARNINGS ANALYZER")
    print("=" * 70)

    # Fetch stocks with recent earnings (last 90 days)
    stocks_with_earnings = analyzer.fetch_recent_earnings(days_back=90)

    if not stocks_with_earnings:
        print("\n⚠ No stocks found with recent earnings in the last 90 days.")
        print("Try increasing the days_back parameter or checking the stock list.")
        return

    print(f"\n✓ Found {len(stocks_with_earnings)} stocks with recent earnings\n")

    # Generate Excel report
    filename = f"NSE_Earnings_Analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    analyzer.generate_excel_report(stocks_with_earnings, filename)

    print("\n" + "=" * 70)
    print(f"Analysis complete! Check {filename}")
    print("=" * 70)

if __name__ == "__main__":
    main()
