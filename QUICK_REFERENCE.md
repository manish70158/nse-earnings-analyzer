# NSE Earnings Analyzer - Quick Reference

## Current Status
✅ **Daily scheduler is ACTIVE**
- Runs every day at 9:00 AM
- Automatically checks for stocks with recent quarterly earnings
- Generates Excel reports with timestamps
- Logs saved in `logs/` directory

## Quick Commands

### Check if scheduler is running
```bash
launchctl list | grep earnings
```
If you see `com.nse.earnings.analyzer`, it's active.

### Run analyzer manually right now
```bash
./run_earnings_analyzer.sh
```

### View recent analysis files
```bash
ls -lht NSE_Earnings_Analysis_*.xlsx | head -5
```

### View latest log
```bash
ls -t logs/earnings_analyzer_*.log | head -1 | xargs tail -50
```

### Uninstall scheduler
```bash
./uninstall_scheduler.sh
```

### Reinstall scheduler
```bash
./install_scheduler.sh
```

## File Structure

```
.
├── nse_earnings_analyzer.py          # Main analyzer script
├── run_earnings_analyzer.sh           # Wrapper script (runs daily)
├── install_scheduler.sh               # Install daily scheduler
├── uninstall_scheduler.sh             # Remove scheduler
├── com.nse.earnings.analyzer.plist    # Schedule configuration
├── requirements.txt                   # Python dependencies
├── README.md                          # Full documentation
├── SCHEDULER_GUIDE.md                 # Detailed scheduler guide
├── logs/                              # Log files
│   ├── earnings_analyzer_*.log        # Daily run logs
│   ├── launchd_stdout.log            # Scheduler output
│   └── launchd_stderr.log            # Scheduler errors
├── NSE_Earnings_Analysis_*.xlsx       # Generated Excel reports
└── venv/                              # Python virtual environment
```

## What Happens Daily?

Every day at 9:00 AM:
1. ✅ Script activates Python virtual environment
2. ✅ Fetches data for 30 major NSE stocks
3. ✅ Identifies stocks with recent quarterly earnings
4. ✅ Performs comprehensive analysis on each stock
5. ✅ Generates Excel file with multiple sheets:
   - Summary sheet
   - Individual stock analysis sheets
   - Detailed comparison sheet
6. ✅ Saves log file with run details
7. ✅ Sends macOS notification (success or failure)
8. ✅ Auto-cleans logs older than 30 days

## Output Files

### Excel Report Structure
- **Summary**: Quick overview of all stocks
- **Individual Sheets**: Detailed metrics for each stock
- **Detailed Comparison**: Side-by-side comparison

### Metrics Included
- Earnings date and company info
- Revenue & earnings (latest, QoQ, YoY growth)
- Valuation (P/E, P/B, PEG ratios)
- Profitability (margins, ROE, ROA)
- Financial health (debt, liquidity)
- Analyst recommendations
- Post-earnings price movement

## Customization

### Change schedule time
Edit `com.nse.earnings.analyzer.plist` and change:
```xml
<key>Hour</key>
<integer>9</integer>    <!-- 0-23 -->
<key>Minute</key>
<integer>0</integer>    <!-- 0-59 -->
```

Then reload:
```bash
./uninstall_scheduler.sh && ./install_scheduler.sh
```

### Add more stocks
Edit `nse_earnings_analyzer.py` and add tickers to `self.nse_stocks` list:
```python
self.nse_stocks = [
    'RELIANCE.NS', 'TCS.NS', 'INFY.NS',
    'YOURTICKER.NS',  # Add here
]
```

### Change lookback period
In `nse_earnings_analyzer.py`, modify the `days_back` parameter:
```python
stocks_with_earnings = analyzer.fetch_recent_earnings(days_back=120)  # Default: 90
```

## Troubleshooting

### Job not running?
1. Check if loaded: `launchctl list | grep earnings`
2. Check logs: `cat logs/launchd_stderr.log`
3. Test manually: `./run_earnings_analyzer.sh`

### No recent earnings found?
- Increase `days_back` in the Python script
- Check if it's earnings season
- Verify stock tickers are correct

### Permission errors?
```bash
chmod +x *.sh
```

## Support Resources

- **Full Documentation**: See `README.md`
- **Scheduler Details**: See `SCHEDULER_GUIDE.md`
- **View Logs**: `ls -lht logs/`
- **Check Status**: `launchctl list | grep earnings`

## Key Dates

- **Installed**: May 22, 2026
- **Schedule**: Daily at 9:00 AM
- **Next Run**: Tomorrow at 9:00 AM (or today if before 9 AM)

---

**Quick Help**: Run `./install_scheduler.sh` for installation info
