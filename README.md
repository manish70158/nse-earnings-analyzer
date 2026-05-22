# NSE Earnings Analyzer

Comprehensive quarterly earnings analyzer for NSE-listed stocks with multi-dimensional analysis and Excel reporting.

## Features

### 1. Automated Earnings Detection
- Scans 30 major NSE stocks for recent quarterly earnings
- Configurable lookback period (default: 90 days)
- Real-time data fetching from Yahoo Finance

### 2. Multi-Dimensional Analysis

Each stock receives comprehensive analysis across:

**Earnings Performance**
- Latest revenue and earnings figures
- Quarter-over-Quarter (QoQ) growth rates
- Year-over-Year (YoY) growth rates
- EPS surprise (actual vs. expected)
- Post-earnings price performance

**Valuation Metrics**
- P/E Ratio (Trailing & Forward)
- Price-to-Book (P/B) Ratio
- PEG Ratio
- Target price from analysts

**Profitability Indicators**
- Profit Margin
- Operating Margin
- Return on Equity (ROE)
- Return on Assets (ROA)

**Financial Health**
- Debt-to-Equity ratio
- Current Ratio
- Quick Ratio

**Analyst Sentiment**
- Analyst recommendations (BUY/HOLD/SELL)
- Target price consensus

### 3. Excel Report Structure

The generated Excel file contains:

**Summary Sheet**
- Quick overview of all stocks with recent earnings
- Key metrics at a glance
- Sortable and filterable data

**Individual Stock Sheets**
- Detailed analysis for each stock
- All metrics organized vertically
- Easy to read format

**Detailed Comparison Sheet**
- Side-by-side comparison of all stocks
- All metrics in one view
- Perfect for screening and comparison

## Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
# Activate virtual environment
source venv/bin/activate

# Run analyzer
python3 nse_earnings_analyzer.py
```

### Customization

Edit the script to customize:

**1. Stock Universe**
Modify the `nse_stocks` list in the `NSEEarningsAnalyzer` class:
```python
self.nse_stocks = [
    'RELIANCE.NS', 'TCS.NS', 'INFY.NS',
    # Add your stocks here
]
```

**2. Lookback Period**
Change the `days_back` parameter in `main()`:
```python
stocks_with_earnings = analyzer.fetch_recent_earnings(days_back=120)  # 120 days
```

**3. Output Filename**
Modify the filename in `main()`:
```python
filename = "My_Custom_Analysis.xlsx"
```

## Output

The analyzer generates an Excel file with naming format:
```
NSE_Earnings_Analysis_YYYYMMDD_HHMMSS.xlsx
```

Example: `NSE_Earnings_Analysis_20260522_224411.xlsx`

## Stock List (Default 30 Stocks)

Blue-chip and large-cap NSE stocks:
- Financial Services: HDFCBANK, ICICIBANK, SBIN, KOTAKBANK, AXISBANK, BAJFINANCE
- Technology: TCS, INFY, WIPRO, HCLTECH, TECHM
- Energy: RELIANCE, NTPC, ONGC, POWERGRID
- Consumer: HINDUNILVR, ITC, NESTLEIND, TITAN, ASIANPAINT
- Automotive: MARUTI, TATAMOTORS
- Metals: TATASTEEL, HINDALCO, JSWSTEEL
- Pharma: SUNPHARMA
- Telecom: BHARTIARTL
- Infrastructure: LT, ULTRACEMCO, ADANIPORTS

## Requirements

- Python 3.8+
- Internet connection (for fetching live data)
- Libraries: yfinance, pandas, openpyxl, lxml, pytz

## Data Source

Data is fetched from Yahoo Finance using the `yfinance` library. Data includes:
- Real-time stock prices
- Historical earnings data
- Quarterly financial statements
- Analyst recommendations
- Company information

## Limitations

- Data accuracy depends on Yahoo Finance
- Some stocks may have incomplete earnings data
- Historical data limited by Yahoo Finance availability
- Earnings dates may be estimates for future quarters

## Error Handling

The analyzer includes robust error handling:
- Skips stocks with missing data
- Continues processing if individual stock fails
- Displays clear progress indicators
- Generates report even with partial data

## Tips

1. **Run after market hours** for most accurate data
2. **Adjust lookback period** during earnings season (increase to 120+ days)
3. **Add more stocks** by editing the stock list
4. **Export to CSV** if needed for further analysis
5. **Schedule runs** using cron/Task Scheduler for automated reports

## Troubleshooting

**No stocks found with recent earnings:**
- Increase `days_back` parameter
- Check if it's earnings season
- Verify stock tickers are correct

**Missing data for specific stocks:**
- Some stocks may have limited data on Yahoo Finance
- Check if ticker symbol is correct
- Try alternative data sources

**Slow execution:**
- Normal for large stock lists
- Each stock requires multiple API calls
- Consider reducing stock list or running in parallel

## Future Enhancements

Potential features to add:
- Historical earnings trend analysis
- Earnings call transcript sentiment
- Peer comparison within sectors
- Earnings surprise correlation with price movement
- Automated email reports
- Database storage for historical tracking
- Interactive dashboard

## License

Free to use and modify for personal and commercial purposes.

## Support

For issues or questions, check the Yahoo Finance API documentation or pandas documentation.

---

**Last Updated:** May 22, 2026
**Version:** 1.0
