# 🚀 NSE Earnings Analyzer - Start Here

Automated daily analysis of NSE stocks with recent quarterly earnings results.

## 📊 What This Does

Automatically scans 30 major NSE stocks daily and generates comprehensive Excel reports for stocks that recently reported quarterly earnings, including:

- 📈 Revenue & Earnings Growth (QoQ & YoY)
- 💰 Valuation Metrics (P/E, P/B, PEG)
- 📊 Profitability (Margins, ROE, ROA)
- 💪 Financial Health (Debt ratios, liquidity)
- 🎯 Analyst Recommendations
- 📉 Post-Earnings Price Movement

## ⚡ Quick Start (Choose One)

### Option 1: GitHub Actions (Recommended) ☁️

**Best for**: Set-it-and-forget-it automation, access from anywhere

✅ **Pros:**
- No local machine needed (runs in cloud)
- Free with GitHub
- Works even when computer is off
- Access reports from anywhere
- Built-in logging and notifications

```bash
# One-time setup
./setup_github.sh

# Follow the prompts to create GitHub repository
# Then enable Actions in repository settings
```

**Runs**: Daily at 9:00 AM IST (3:30 AM UTC)
**Documentation**: See `GITHUB_ACTIONS_SETUP.md`

---

### Option 2: Local Scheduler (macOS) 💻

**Best for**: Local control, immediate access to files

✅ **Pros:**
- Files saved locally
- No GitHub account needed
- Faster access to reports
- Full control over timing

```bash
# One-time setup
./install_scheduler.sh
```

**Runs**: Daily at 9:00 AM (configurable)
**Documentation**: See `SCHEDULER_GUIDE.md`

---

### Option 3: Manual Runs 🎮

**Best for**: On-demand analysis, testing, occasional use

```bash
# Activate virtual environment
source venv/bin/activate

# Run analyzer
python3 nse_earnings_analyzer.py
```

**Documentation**: See `README.md`

## 📁 Output Files

Each run generates:

```
NSE_Earnings_Analysis_YYYYMMDD_HHMMSS.xlsx
├── Summary Sheet (overview of all stocks)
├── Individual Stock Sheets (detailed analysis)
└── Detailed Comparison Sheet (side-by-side)
```

## 🎯 Covered Stocks (30 Major NSE Companies)

**Financial Services**: HDFC Bank, ICICI Bank, SBI, Kotak Bank, Axis Bank, Bajaj Finance

**Technology**: TCS, Infosys, Wipro, HCL Tech, Tech Mahindra

**Energy**: Reliance, NTPC, ONGC, Power Grid

**Consumer**: Hindustan Unilever, ITC, Nestlé India, Titan, Asian Paints

**Automotive**: Maruti Suzuki, Tata Motors

**Metals & Mining**: Tata Steel, Hindalco, JSW Steel

**Pharma**: Sun Pharma

**Telecom**: Bharti Airtel

**Infrastructure**: L&T, UltraTech Cement, Adani Ports

## 📚 Documentation

| Document | Description |
|----------|-------------|
| `GITHUB_ACTIONS_SETUP.md` | Complete guide for cloud automation |
| `SCHEDULER_GUIDE.md` | Local macOS scheduling guide |
| `README.md` | Full technical documentation |
| `QUICK_REFERENCE.md` | Common commands and tips |
| `START_HERE.md` | This file - getting started guide |

## 🔧 Customization

### Add More Stocks

Edit `nse_earnings_analyzer.py`:

```python
self.nse_stocks = [
    'RELIANCE.NS', 'TCS.NS', 'INFY.NS',
    'YOUR_STOCK.NS',  # Add your stocks here
]
```

### Change Analysis Period

Default: Last 90 days. To change:

```python
# In nse_earnings_analyzer.py, main() function
stocks_with_earnings = analyzer.fetch_recent_earnings(days_back=120)
```

### Modify Schedule

**GitHub Actions**: Edit `.github/workflows/daily-earnings-analysis.yml`
```yaml
schedule:
  - cron: '30 14 * * *'  # 8:00 PM IST
```

**Local Scheduler**: Run `./install_scheduler.sh` again or edit plist file

## 🆘 Troubleshooting

### No stocks with recent earnings?
- Increase `days_back` parameter (default: 90)
- Check if it's earnings season
- Verify stock tickers are correct

### GitHub Actions not running?
- Check Actions tab is enabled
- Verify cron schedule is correct
- Enable "Read and write permissions" in settings

### Local scheduler not working?
```bash
# Check status
launchctl list | grep earnings

# View logs
ls -lht logs/
```

### Python/dependency issues?
```bash
# Recreate virtual environment
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 💡 Tips

1. **First Time**: Test with manual run first to verify everything works
2. **GitHub Actions**: Remember to enable workflow permissions
3. **Local Scheduler**: Ensure Mac is awake at scheduled time
4. **Data Quality**: Yahoo Finance data may have delays or gaps
5. **Earnings Season**: Most results appear quarterly (Jan, Apr, Jul, Oct)

## 📞 Quick Help Commands

```bash
# Test run now
./run_earnings_analyzer.sh  # Local
# OR: GitHub Actions → Run workflow

# Check what's scheduled
launchctl list | grep earnings  # Local
# OR: GitHub → Actions tab

# View recent reports
ls -lht NSE_Earnings_Analysis_*.xlsx | head -5

# View logs
ls -lht logs/  # Local
# OR: GitHub → Actions → Latest run
```

## 🎯 Recommended Setup Path

**For Most Users:**
1. ✅ Test with manual run first
2. ✅ Set up GitHub Actions (cloud automation)
3. ✅ Download reports from Actions artifacts
4. ✅ Optionally enable auto-commit to access in `reports/` folder

**For Local-Only Users:**
1. ✅ Test with manual run first
2. ✅ Run `./install_scheduler.sh`
3. ✅ Check logs to verify scheduled runs work

## 📊 Expected Results

**During Earnings Season**: 15-30 stocks with recent results
**Off Season**: 0-10 stocks with recent results

**Each report includes**:
- ✅ 20+ metrics per stock
- ✅ Growth rates (QoQ, YoY)
- ✅ Valuation comparisons
- ✅ Analyst recommendations
- ✅ Post-earnings price movement

## 🔄 Updates & Maintenance

### Add new stocks
```bash
# Edit nse_earnings_analyzer.py
git add nse_earnings_analyzer.py
git commit -m "Add new stocks"
git push  # For GitHub Actions
```

### Update dependencies
```bash
pip install --upgrade yfinance pandas openpyxl
pip freeze > requirements.txt
```

### Backup reports
```bash
# Local
cp NSE_Earnings_Analysis_*.xlsx ~/backups/

# GitHub: Already backed up in repository/artifacts
```

## ✅ Success Checklist

- [ ] Tested manual run successfully
- [ ] Virtual environment created and working
- [ ] Excel file generated with data
- [ ] Chose automation method (GitHub or Local)
- [ ] Set up chosen automation method
- [ ] Verified first scheduled run works
- [ ] Know where to access reports
- [ ] Bookmarked documentation

## 🎉 You're All Set!

Your NSE Earnings Analyzer is now running automatically!

**Next Steps:**
- Wait for next scheduled run (or trigger manually)
- Access reports from configured location
- Customize stock list if needed
- Set up notifications (optional)

---

**Questions?** Check the relevant documentation:
- 🌐 Cloud automation → `GITHUB_ACTIONS_SETUP.md`
- 💻 Local scheduling → `SCHEDULER_GUIDE.md`
- 🔧 Technical details → `README.md`
- ⚡ Quick commands → `QUICK_REFERENCE.md`

**Happy Analyzing! 📈**
