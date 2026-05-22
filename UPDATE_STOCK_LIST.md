# Updating NSE Stock List

## Overview

The analyzer uses a comprehensive list of 2,300+ NSE stocks as a fallback when the NSE API is unavailable. This list is stored in `nse_stocks_list.json`.

## Current Stock List

- **File**: `nse_stocks_list.json`
- **Total Stocks**: 2,364 NSE stocks
- **Last Updated**: Check the `last_updated` field in the file
- **Source**: NSE Archives (EQUITY_L.csv)

## When to Update

You should update the stock list when:
- New companies get listed on NSE
- Companies get delisted
- Every 3-6 months for regular maintenance
- When you notice missing stocks in the analysis

## How to Update

### Quick Update (Recommended)

```bash
# Run the fetch script
python3 fetch_nse_stocks_list.py
```

This will:
1. Connect to NSE archives
2. Fetch the latest equity list
3. Update `nse_stocks_list.json` with 2,300+ stocks
4. Show you a summary of fetched stocks

### Manual Update

If you want to manually add/remove stocks:

1. Open `nse_stocks_list.json`
2. Edit the `stocks` array
3. Update the `total_stocks` count
4. Update the `last_updated` timestamp
5. Save the file

### Verify the Update

```bash
# Test that the analyzer loads the new list
python3 test_nse_integration.py
```

## Stock List Format

The `nse_stocks_list.json` file has this structure:

```json
{
  "last_updated": "2026-05-22 23:10:00",
  "total_stocks": 2364,
  "stocks": [
    "20MICRONS.NS",
    "21STCENMGM.NS",
    "360ONE.NS",
    ...
    "ZOMATO.NS",
    "ZOTA.NS",
    "ZUARI.NS"
  ]
}
```

## Stock Naming Convention

- All stocks use Yahoo Finance format: `SYMBOL.NS`
- `.NS` suffix indicates NSE (National Stock Exchange)
- Symbols are in uppercase
- Special characters are handled by Yahoo Finance

## Automation

### For GitHub Actions

The stock list file is committed to the repository, so GitHub Actions will automatically use it as fallback. To update it:

1. Run `python3 fetch_nse_stocks_list.py` locally
2. Commit the updated `nse_stocks_list.json`
3. Push to GitHub

```bash
git add nse_stocks_list.json
git commit -m "Update NSE stock list - $(date +'%Y-%m-%d')"
git push
```

### Scheduled Updates

You can add this to your GitHub Actions workflow to auto-update monthly:

```yaml
# Add to .github/workflows/update-stock-list.yml
name: Update NSE Stock List

on:
  schedule:
    - cron: '0 0 1 * *'  # First day of every month
  workflow_dispatch:  # Manual trigger

jobs:
  update-stock-list:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests beautifulsoup4
      - name: Fetch latest stock list
        run: python3 fetch_nse_stocks_list.py
      - name: Commit updated list
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add nse_stocks_list.json
          git diff --staged --quiet || git commit -m "Update NSE stock list - $(date +'%Y-%m-%d')"
          git push
```

## Troubleshooting

### Problem: Fetch script returns 0 stocks

**Solutions:**
1. Check internet connection
2. NSE website might be temporarily down - try later
3. NSE archive URL might have changed - check NSE website
4. The existing file will continue to work

### Problem: Some stocks not found in Yahoo Finance

**Cause:** Not all NSE stocks are available on Yahoo Finance

**Solution:** This is normal. The analyzer will:
1. Skip stocks with no data
2. Continue with remaining stocks
3. Generate report for available data

### Problem: Stock list file too large

**Current size:** ~42KB (2,364 stocks)

**Not a problem:** The file is small and commits quickly. If it grows beyond 1MB:
1. Consider using `.gitattributes` for LFS
2. Or generate it dynamically in GitHub Actions

### Problem: Outdated stock symbols

**Solution:** Some companies change their symbols. To handle this:
1. Update the stock list monthly
2. The analyzer will skip invalid symbols automatically
3. Yahoo Finance usually redirects old symbols to new ones

## Performance Considerations

### Large Stock List Impact

With 2,364 stocks:
- **API calls**: ~2,364 requests to Yahoo Finance
- **Time**: ~30-60 minutes for full analysis
- **Rate limiting**: Yahoo Finance may throttle requests

### Optimization Strategies

1. **Filter by recent activity** (Already implemented)
   - Only analyzes stocks with earnings in the lookback period
   - Typical result: 50-100 stocks during earnings season

2. **Parallel processing** (Future enhancement)
   - Process multiple stocks simultaneously
   - Reduce total time by 50-70%

3. **Caching** (Future enhancement)
   - Cache stock data for 24 hours
   - Reduce repeated API calls

4. **Smart filtering** (Current approach)
   - NSE API gives us stocks with recent earnings
   - Fallback list only used when NSE fails
   - Most runs will analyze 50-100 stocks, not all 2,364

## Best Practices

### For Development
- Use `use_nse_api=False` for testing to avoid NSE rate limits
- Test with a smaller subset first
- Update stock list before major releases

### For Production
- Keep `use_nse_api=True` (default)
- Update stock list every 3-6 months
- Monitor for missing stocks in earnings season

### For GitHub Actions
- Commit the stock list file to repository
- Let NSE API do the primary work
- Fallback list ensures reliability
- Consider monthly auto-updates (optional)

## Alternative Sources

If NSE archives are unavailable, you can fetch from:

1. **NSE Official Website**
   - https://www.nseindia.com/market-data/live-equity-market
   - Manual download of equity list

2. **BSE (Bombay Stock Exchange)**
   - Many companies are listed on both NSE and BSE
   - https://www.bseindia.com/

3. **Yahoo Finance Screener**
   - Search for Indian stocks
   - Filter by exchange: NSE

4. **Third-party APIs**
   - Alpha Vantage (limited free tier)
   - Financial Modeling Prep (paid)
   - IEX Cloud (limited free tier)

## Support

### Questions?

- Check if `nse_stocks_list.json` exists
- Verify it contains 2,000+ stocks
- Run `python3 fetch_nse_stocks_list.py` to regenerate
- The analyzer will use a minimal fallback if file is missing

### Reporting Issues

If stocks are missing or incorrect:
1. Note the specific stock symbols
2. Check if they exist on Yahoo Finance
3. Verify they're listed on NSE
4. Update the issue in the repository

---

**Last Updated:** May 22, 2026
**Current List:** 2,364 stocks
**Next Update:** June 2026 (recommended)
