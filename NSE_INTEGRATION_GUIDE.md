# NSE Website Integration Guide

## Overview

The NSE Earnings Analyzer now features:
1. **Real-time NSE integration** - Fetches earnings announcements directly from NSE website
2. **Comprehensive fallback** - Complete list of 2,364 NSE stocks for offline/fallback mode

This provides comprehensive coverage of all stocks with recent financial results.

## What Changed

### 1. New Dependencies
Added to `requirements.txt`:
- `requests>=2.31.0` - For HTTP requests to NSE APIs
- `beautifulsoup4>=4.12.0` - For HTML parsing (fallback scraping)
- `pytz>=2023.3` - For timezone handling (already used, now explicit)

### 2. Enhanced NSEEarningsAnalyzer Class

#### New Features:
- **NSE API Integration**: Fetches earnings calendar from NSE website
- **Multiple Endpoint Support**: Tries different NSE API endpoints for reliability
- **Web Scraping Fallback**: If APIs fail, falls back to scraping NSE results page
- **Automatic Fallback**: Uses curated stock list if NSE is unavailable
- **Smart Filtering**: Filters announcements for result-related keywords

#### New Methods:
1. `init_nse_session()` - Initializes authenticated session with NSE website
2. `fetch_nse_results_calendar(days_back)` - Fetches earnings from NSE APIs
3. `scrape_nse_results_page(session, days_back)` - Scrapes NSE results page as fallback

#### Modified Methods:
- `__init__()` - Now accepts `use_nse_api` parameter (default: True)
- `fetch_recent_earnings()` - First fetches stock list from NSE, then analyzes

### 3. Configuration Options

```python
# Enable NSE integration (recommended)
analyzer = NSEEarningsAnalyzer(use_nse_api=True)

# Disable NSE integration (use fallback list only)
analyzer = NSEEarningsAnalyzer(use_nse_api=False)
```

## How It Works

### Data Flow

```
┌─────────────────┐
│  NSE Website    │
│  APIs/Pages     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      Success     ┌──────────────┐
│ Fetch Earnings  │─────────────────▶│ Stock List   │
│ Announcements   │                  │ (Dynamic)    │
└────────┬────────┘                  └──────┬───────┘
         │                                  │
         │ Failure/No Data                 │
         ▼                                  │
┌─────────────────┐                        │
│ Fallback List   │                        │
│ (30 stocks)     │◀───────────────────────┘
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Yahoo Finance   │
│ Detailed Data   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Excel Report    │
│ Generation      │
└─────────────────┘
```

### NSE Data Fetching Process

1. **Initialize Session**
   - Create HTTP session with browser-like headers
   - Visit NSE homepage to get cookies
   - Wait briefly to avoid rate limiting

2. **Try Multiple Endpoints**
   - Corporate announcements API
   - Results calendar API
   - Each endpoint may have different data structures

3. **Filter Results**
   - Look for keywords: "result", "financial", "quarterly", "annual", "earning"
   - Extract stock symbols (e.g., "RELIANCE")
   - Convert to Yahoo Finance format (e.g., "RELIANCE.NS")

4. **Fallback Mechanisms**
   - If APIs fail, try web scraping
   - If scraping fails, use curated stock list
   - Always ensures analyzer works

## Installation

```bash
# Update dependencies
pip install -r requirements.txt

# Or install new packages individually
pip install requests beautifulsoup4 pytz
```

## Usage Examples

### Basic Usage (with NSE integration)
```bash
python nse_earnings_analyzer.py
```

Output:
```
======================================================================
NSE EARNINGS ANALYZER
With Real-Time NSE Website Integration
======================================================================

📡 Fetching earnings calendar from NSE website...
  Trying endpoint: corporates-corporateActions...
  ✓ Found 150 announcements
    📊 RELIANCE
    📊 TCS
    📊 INFY
    ...

✓ Successfully fetched 45 stocks from NSE

📊 Analyzing earnings data for 45 NSE stocks...
Processing RELIANCE.NS... ✓ New earnings found
Processing TCS.NS... ✓ New earnings found
...
```

### Disable NSE Integration
Modify `main()` in `nse_earnings_analyzer.py`:
```python
def main():
    # Use fallback list only
    analyzer = NSEEarningsAnalyzer(use_nse_api=False)
    ...
```

## Testing

### Test NSE Connectivity
```python
from nse_earnings_analyzer import NSEEarningsAnalyzer

analyzer = NSEEarningsAnalyzer(use_nse_api=True)
stocks = analyzer.fetch_nse_results_calendar(days_back=30)

if stocks:
    print(f"✓ NSE integration working! Found {len(stocks)} stocks")
else:
    print("⚠ NSE integration failed, will use fallback list")
```

### Expected Output
- **Success**: List of 20-100+ stock symbols (depends on earnings season)
- **Failure**: `None` (will trigger fallback to 30 stocks)

## Benefits

### 1. Comprehensive Coverage
- **Before**: Only 30 hardcoded stocks
- **After NSE API**: 50-100+ stocks with recent earnings (dynamic)
- **After Fallback**: Complete coverage of 2,364 NSE stocks (all sectors, all market caps)

### 2. Real-Time Data
- **Before**: Manual updates needed to add new stocks
- **After**: Automatically discovers all stocks with recent earnings

### 3. Reliability
- **Before**: Single data source (Yahoo Finance), limited stock list
- **After**: NSE + Yahoo Finance, with comprehensive fallback of 2,364 stocks

### 4. Earnings Season Optimization
- **Q1/Q2/Q3/Q4 Quarters**: Automatically finds 100+ stocks
- **Off-Season**: Falls back to major stocks

## Troubleshooting

### Issue: "Could not initialize NSE session"
**Cause**: Network issues or NSE website down
**Solution**:
- Check internet connection
- Try again in a few minutes
- Analyzer will use fallback list automatically

### Issue: "No results found from NSE"
**Cause**: Not earnings season, or API structure changed
**Solution**:
- Increase `days_back` parameter
- Check if it's earnings season (Jan/Apr/Jul/Oct)
- Analyzer will use fallback list automatically

### Issue: Too many stocks, analysis is slow
**Cause**: NSE returns many stocks during earnings season
**Solution**:
- Reduce `days_back` parameter (default: 90 days)
- Or disable NSE integration: `use_nse_api=False`
- Or filter by market cap in the code

### Issue: Rate limiting errors
**Cause**: Too many requests to NSE website
**Solution**:
- Wait 5-10 minutes before retrying
- Analyzer includes delays, but aggressive use may trigger limits
- Consider running during off-peak hours

## Configuration Tips

### For Daily Automated Runs
```python
# Recommended settings for GitHub Actions
analyzer = NSEEarningsAnalyzer(use_nse_api=True)
stocks = analyzer.fetch_recent_earnings(days_back=7)  # Last week only
```

### For Weekly Deep Analysis
```python
# Comprehensive weekly scan
analyzer = NSEEarningsAnalyzer(use_nse_api=True)
stocks = analyzer.fetch_recent_earnings(days_back=90)  # Last quarter
```

### For Testing/Development
```python
# Faster testing with fallback list
analyzer = NSEEarningsAnalyzer(use_nse_api=False)
stocks = analyzer.fetch_recent_earnings(days_back=30)
```

## Performance

### NSE API Fetching
- **Time**: 5-15 seconds
- **Data**: 50-100 stocks (earnings season) or 10-30 stocks (off-season)
- **Network**: 2-3 HTTP requests

### Overall Analysis
- **Before**: ~2-3 minutes for 30 stocks
- **After**: ~5-10 minutes for 50-100 stocks (during earnings season)

### GitHub Actions
- **Daily Run**: ~10 minutes total (including setup)
- **Free Tier**: Well within limits (2000 minutes/month)

## Future Enhancements

Potential improvements:
1. Cache NSE data for 24 hours to reduce API calls
2. Add sector filtering (analyze only specific sectors)
3. Add market cap filtering (only large-cap or mid-cap)
4. Parallel processing for faster analysis
5. Add BSE (Bombay Stock Exchange) integration
6. Historical earnings announcement tracking

## NSE API Documentation

### Endpoints Used

1. **Corporate Announcements**
   ```
   https://www.nseindia.com/api/corporates-corporateActions
   ```
   - Returns: List of all corporate actions
   - Filter: Date range, announcement type

2. **Results Announcements**
   ```
   https://www.nseindia.com/api/results-announcements
   ```
   - Returns: Scheduled results calendar
   - Data: Upcoming and recent results

3. **Results Page (Scraping Fallback)**
   ```
   https://www.nseindia.com/companies-listing/corporate-filings-financial-results
   ```
   - HTML page with results information
   - Used only if APIs fail

### Response Format
```json
{
  "data": [
    {
      "symbol": "RELIANCE",
      "companyName": "Reliance Industries Limited",
      "subject": "Financial Results - Q4 FY 2025-26",
      "date": "22-05-2026",
      ...
    }
  ]
}
```

## Support

### Resources
- NSE Website: https://www.nseindia.com
- NSE Results Calendar: https://www.nseindia.com/companies-listing/corporate-filings-financial-results
- Yahoo Finance: https://finance.yahoo.com

### Common Issues
- Check GitHub Issues for reported problems
- Review error logs for specific error messages
- Test with `use_nse_api=False` to isolate NSE-related issues

---

**Last Updated:** May 22, 2026
**Version:** 2.0 (NSE Integration)
