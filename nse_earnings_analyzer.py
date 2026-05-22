#!/usr/bin/env python3
"""
NSE Earnings Analyzer
Fetches recent quarterly earnings data for NSE stocks and generates comprehensive analysis
Now with NSE website integration for real-time earnings announcements
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import pytz
import json
import os
import warnings
import requests
from bs4 import BeautifulSoup
import time
warnings.filterwarnings('ignore')

class NSEEarningsAnalyzer:
    def __init__(self, tracking_file='last_analyzed.json', use_nse_api=True, stocks_list_file='nse_stocks_list.json'):
        # Load comprehensive fallback stock list from file
        self.stocks_list_file = stocks_list_file
        self.fallback_stocks = self.load_fallback_stocks()

        self.nse_stocks = []
        self.use_nse_api = use_nse_api
        self.earnings_data = {}
        self.tracking_file = tracking_file
        self.last_analyzed = self.load_tracking_data()

        # NSE API headers to mimic browser request
        self.nse_headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
        }
        self.nse_session = None

    def load_fallback_stocks(self):
        """Load comprehensive NSE stock list from file"""
        try:
            if os.path.exists(self.stocks_list_file):
                with open(self.stocks_list_file, 'r') as f:
                    data = json.load(f)
                    stocks = data.get('stocks', [])
                    print(f"✓ Loaded {len(stocks)} stocks from {self.stocks_list_file}")
                    return stocks
            else:
                print(f"⚠ Stock list file not found: {self.stocks_list_file}")
                print("  Run: python3 fetch_nse_stocks_list.py")
                # Minimal fallback of major stocks
                return [
                    'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'ICICIBANK.NS',
                    'HINDUNILVR.NS', 'SBIN.NS', 'BHARTIARTL.NS', 'ITC.NS', 'KOTAKBANK.NS',
                    'LT.NS', 'AXISBANK.NS', 'ASIANPAINT.NS', 'MARUTI.NS', 'TITAN.NS',
                    'SUNPHARMA.NS', 'WIPRO.NS', 'ULTRACEMCO.NS', 'NESTLEIND.NS', 'BAJFINANCE.NS',
                    'HCLTECH.NS', 'TECHM.NS', 'POWERGRID.NS', 'NTPC.NS', 'ONGC.NS',
                    'TATAMOTORS.NS', 'TATASTEEL.NS', 'ADANIPORTS.NS', 'JSWSTEEL.NS', 'HINDALCO.NS'
                ]
        except Exception as e:
            print(f"⚠ Error loading stock list: {e}")
            # Return minimal fallback
            return [
                'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'ICICIBANK.NS',
                'HINDUNILVR.NS', 'SBIN.NS', 'BHARTIARTL.NS', 'ITC.NS', 'KOTAKBANK.NS',
            ]

    def load_tracking_data(self):
        """Load previously analyzed earnings dates from tracking file"""
        if os.path.exists(self.tracking_file):
            try:
                with open(self.tracking_file, 'r') as f:
                    data = json.load(f)
                    # Convert string dates back to datetime
                    return {
                        ticker: datetime.fromisoformat(date).replace(tzinfo=pytz.UTC)
                        for ticker, date in data.items()
                    }
            except Exception as e:
                print(f"Warning: Could not load tracking file: {e}")
                return {}
        return {}

    def save_tracking_data(self, new_earnings):
        """Save analyzed earnings dates to tracking file"""
        try:
            # Merge with existing data
            tracking_data = self.last_analyzed.copy()

            for stock_data in new_earnings:
                ticker = stock_data['ticker']
                earnings_date = stock_data['earnings_date']

                # Update if this is a newer earnings date
                if ticker not in tracking_data or earnings_date > tracking_data[ticker]:
                    tracking_data[ticker] = earnings_date

            # Convert datetime to string for JSON serialization
            data_to_save = {
                ticker: date.isoformat()
                for ticker, date in tracking_data.items()
            }

            with open(self.tracking_file, 'w') as f:
                json.dump(data_to_save, f, indent=2)

            print(f"✓ Tracking data updated: {self.tracking_file}")
        except Exception as e:
            print(f"Warning: Could not save tracking file: {e}")

    def init_nse_session(self):
        """Initialize NSE session with cookies"""
        if self.nse_session is None:
            self.nse_session = requests.Session()
            # Get cookies by visiting NSE homepage first
            try:
                self.nse_session.get('https://www.nseindia.com', headers=self.nse_headers, timeout=10)
                time.sleep(1)  # Small delay to avoid rate limiting
            except Exception as e:
                print(f"Warning: Could not initialize NSE session: {e}")
        return self.nse_session

    def fetch_nse_results_calendar(self, days_back=90):
        """Fetch financial results calendar from NSE website"""
        print("\n📡 Fetching earnings calendar from NSE website...")

        stocks_from_nse = []
        session = self.init_nse_session()
        if session is None:
            print("⚠ Could not establish NSE session, using fallback stock list")
            return None

        try:
            # NSE API endpoint for corporate announcements
            # Filter for financial results
            from_date = (datetime.now() - timedelta(days=days_back)).strftime('%d-%m-%Y')
            to_date = datetime.now().strftime('%d-%m-%Y')

            # Try multiple NSE endpoints
            endpoints_to_try = [
                # Corporate announcements API
                f'https://www.nseindia.com/api/corporates-corporateActions?index=equities&from_date={from_date}&to_date={to_date}',
                # Results calendar
                'https://www.nseindia.com/api/results-announcements',
            ]

            for endpoint in endpoints_to_try:
                try:
                    print(f"  Trying endpoint: {endpoint.split('/')[-1]}...")
                    response = session.get(endpoint, headers=self.nse_headers, timeout=15)

                    if response.status_code == 200:
                        data = response.json()

                        # Parse response based on endpoint structure
                        if isinstance(data, list):
                            announcements = data
                        elif isinstance(data, dict):
                            announcements = data.get('data', []) or data.get('results', [])
                        else:
                            continue

                        print(f"  ✓ Found {len(announcements)} announcements")

                        # Extract unique stock symbols
                        for item in announcements:
                            # Different endpoints have different structures
                            symbol = (item.get('symbol') or
                                    item.get('sm_name') or
                                    item.get('companyName', '')).strip()

                            # Filter for result-related announcements
                            subject = str(item.get('subject', '') or
                                        item.get('desc', '') or
                                        item.get('purpose', '')).lower()

                            is_result = any(keyword in subject for keyword in [
                                'result', 'financial', 'quarterly', 'annual',
                                'earning', 'q1', 'q2', 'q3', 'q4', 'fy'
                            ])

                            if symbol and is_result:
                                # Convert to Yahoo Finance format
                                yf_symbol = f"{symbol}.NS"
                                if yf_symbol not in stocks_from_nse:
                                    stocks_from_nse.append(yf_symbol)
                                    print(f"    📊 {symbol}")

                        if stocks_from_nse:
                            break  # Success, no need to try other endpoints

                    time.sleep(1)  # Rate limiting

                except Exception as e:
                    print(f"  ✗ Error with endpoint: {str(e)[:50]}")
                    continue

            # Alternative: Scrape NSE results page if API doesn't work
            if not stocks_from_nse:
                print("  Attempting to scrape NSE results page...")
                stocks_from_nse = self.scrape_nse_results_page(session, days_back)

        except Exception as e:
            print(f"⚠ Error fetching from NSE: {str(e)}")
            return None

        if stocks_from_nse:
            print(f"\n✓ Successfully fetched {len(stocks_from_nse)} stocks from NSE")
            return list(set(stocks_from_nse))  # Remove duplicates
        else:
            print("⚠ No results found from NSE, will use fallback list")
            return None

    def scrape_nse_results_page(self, session, days_back=90):
        """Fallback: Scrape NSE financial results page"""
        stocks = []
        try:
            # NSE financial results page
            url = 'https://www.nseindia.com/companies-listing/corporate-filings-financial-results'
            response = session.get(url, headers=self.nse_headers, timeout=15)

            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')

                # Look for stock symbols in the page
                # This is a simplified approach - adjust based on actual page structure
                links = soup.find_all('a', href=True)
                for link in links:
                    text = link.get_text().strip()
                    # NSE symbols are typically uppercase letters
                    if text and text.isupper() and len(text) <= 20 and text.isalpha():
                        stocks.append(f"{text}.NS")

                print(f"  ✓ Scraped {len(stocks)} symbols from results page")

        except Exception as e:
            print(f"  ✗ Error scraping NSE page: {str(e)[:50]}")

        return stocks

    def fetch_recent_earnings(self, days_back=90):
        """Fetch stocks that reported earnings in the last N days"""

        # First, try to get stocks from NSE website if enabled
        if self.use_nse_api:
            nse_stocks = self.fetch_nse_results_calendar(days_back)
            if nse_stocks:
                self.nse_stocks = nse_stocks
                print(f"\n✓ Using {len(self.nse_stocks)} stocks from NSE")
            else:
                self.nse_stocks = self.fallback_stocks
                print(f"\n⚠ Using fallback list of {len(self.nse_stocks)} stocks")
        else:
            self.nse_stocks = self.fallback_stocks
            print(f"\nUsing fallback list of {len(self.nse_stocks)} stocks")

        print(f"\n📊 Analyzing earnings data for {len(self.nse_stocks)} NSE stocks...")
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

                    # Check if within cutoff date
                    if latest_earnings_date >= cutoff_date:
                        # Check if already analyzed
                        if ticker in self.last_analyzed:
                            last_date = self.last_analyzed[ticker]
                            if latest_earnings_date <= last_date:
                                print("⊘ Already analyzed")
                                continue

                        print("✓ New earnings found")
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
    analyzer = NSEEarningsAnalyzer(use_nse_api=True)

    print("=" * 70)
    print("NSE EARNINGS ANALYZER")
    print("With Real-Time NSE Website Integration")
    print("=" * 70)

    # Fetch stocks with recent earnings (last 90 days)
    stocks_with_earnings = analyzer.fetch_recent_earnings(days_back=90)

    if not stocks_with_earnings:
        print("\n⚠ No new earnings found.")
        print("All stocks with recent earnings have already been analyzed.")
        print("Check the tracking file (last_analyzed.json) for details.")
        return

    print(f"\n✓ Found {len(stocks_with_earnings)} stocks with NEW earnings\n")

    # Generate Excel report
    filename = f"NSE_Earnings_Analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    analyzer.generate_excel_report(stocks_with_earnings, filename)

    # Save tracking data to avoid duplicates in future runs
    analyzer.save_tracking_data(stocks_with_earnings)

    print("\n" + "=" * 70)
    print(f"Analysis complete! Check {filename}")
    print(f"Tracked {len(stocks_with_earnings)} new earnings in {analyzer.tracking_file}")
    print("=" * 70)

if __name__ == "__main__":
    main()
