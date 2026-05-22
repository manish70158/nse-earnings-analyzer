# NSE Earnings Analyzer

Comprehensive quarterly earnings analyzer for NSE-listed stocks with multi-dimensional analysis and Excel reporting.

## 🆕 NEW: Real-Time NSE Website Integration

The analyzer now automatically fetches the list of stocks with recent earnings from the NSE website, providing:
- **Real-time earnings calendar** from NSE corporate announcements
- **Automatic stock discovery** - no need for manual stock lists
- **Comprehensive coverage** - analyzes all stocks with recent results, not just a predefined list
- **Fallback mechanism** - uses comprehensive list of 2,364 NSE stocks if NSE API is unavailable

## Features

### 1. Automated Earnings Detection
- **Fetches real-time earnings announcements from NSE website** (NEW!)
- Scans all stocks with recent financial results
- Configurable lookback period (default: 90 days)
- Real-time data fetching from Yahoo Finance
- Falls back to 2,364 NSE stocks if NSE data unavailable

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

## How NSE Integration Works

The analyzer now uses a two-stage approach:

**Stage 1: Fetch Earnings Calendar from NSE**
1. Connects to NSE website APIs
2. Fetches corporate announcements for financial results
3. Extracts stock symbols with recent earnings
4. Filters for result-related announcements (quarterly/annual results)

**Stage 2: Detailed Analysis via Yahoo Finance**
1. Takes the stock list from NSE
2. Fetches comprehensive data from Yahoo Finance
3. Performs multi-dimensional analysis
4. Generates detailed Excel reports

**Fallback Mechanism:**
- If NSE website is unavailable or returns no data
- Automatically falls back to comprehensive list of 2,364 NSE stocks
- Ensures the analyzer always works reliably with complete market coverage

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

**1. NSE Integration**
Enable or disable NSE website integration:
```python
# Use NSE website to fetch stocks (recommended)
analyzer = NSEEarningsAnalyzer(use_nse_api=True)

# Or use only fallback list
analyzer = NSEEarningsAnalyzer(use_nse_api=False)
```

**2. Fallback Stock List**
Modify the `fallback_stocks` list to change default stocks:
```python
self.fallback_stocks = [
    'RELIANCE.NS', 'TCS.NS', 'INFY.NS',
    # Add your stocks here
]
```

**3. Lookback Period**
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

## Stock List

### Comprehensive NSE Coverage (2,364 Stocks)

The analyzer now includes a comprehensive list of all NSE-listed stocks:
- **Total stocks**: 2,364 NSE equities
- **All sectors**: Complete market coverage
- **All market caps**: Large-cap, mid-cap, and small-cap stocks
- **Source**: NSE Archives (EQUITY_L.csv)
- **File**: `nse_stocks_list.json`

### Stock Categories Included
- Financial Services (Banks, NBFCs, Insurance)
- Technology (IT Services, Software)
- Energy (Oil & Gas, Power)
- Consumer Goods (FMCG, Durables)
- Automotive (Auto, Auto Components)
- Metals & Mining
- Pharmaceuticals
- Telecom
- Infrastructure & Construction
- Real Estate
- Media & Entertainment
- And many more...

### Updating the Stock List

To update the stock list with latest NSE listings:
```bash
python3 fetch_nse_stocks_list.py
```

See `UPDATE_STOCK_LIST.md` for detailed instructions.

## Requirements

- Python 3.8+
- Internet connection (for fetching live data)
- Libraries: yfinance, pandas, openpyxl, lxml, pytz

## Data Sources

**Primary Sources:**

1. **NSE Website** (for earnings calendar)
   - Corporate announcements API
   - Financial results calendar
   - Real-time earnings data
   - Provides comprehensive list of all stocks with recent results

2. **Yahoo Finance** (for detailed analysis)
   - Real-time stock prices
   - Historical earnings data
   - Quarterly financial statements
   - Analyst recommendations
   - Company information

**Data Flow:**
NSE Website → Stock List → Yahoo Finance → Detailed Analysis → Excel Report

## Limitations

- NSE API may have rate limits or temporary unavailability
- Data accuracy for analysis depends on Yahoo Finance
- Some stocks may have incomplete earnings data on Yahoo Finance
- Historical data limited by Yahoo Finance availability
- Earnings dates may be estimates for future quarters
- NSE website structure changes may affect data fetching (fallback available)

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

**NSE API not working:**
- Check internet connection
- NSE website may be temporarily down
- Analyzer will automatically fall back to default stock list
- Try again later or disable NSE integration: `use_nse_api=False`

**No stocks found with recent earnings:**
- Increase `days_back` parameter
- Check if it's earnings season
- Verify stock tickers are correct
- Try running with `use_nse_api=True` for broader coverage

**Missing data for specific stocks:**
- Some stocks may have limited data on Yahoo Finance
- NSE-listed stocks may not have complete data on Yahoo Finance
- Check if ticker symbol is correct (should end with .NS)
- Analyzer will skip stocks with missing data and continue

**Slow execution:**
- Normal for large stock lists, especially when using NSE integration
- Each stock requires multiple API calls
- NSE API fetching adds 5-10 seconds at the start
- Consider reducing lookback period or running during off-peak hours

**"Connection timeout" or "Rate limit" errors:**
- NSE website has rate limiting
- Wait a few minutes and try again
- Analyzer includes delays to minimize rate limiting
- Fallback list will be used automatically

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
