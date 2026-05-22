# NSE Earnings Analyzer - GitHub Actions Setup

Run the NSE Earnings Analyzer automatically every day using GitHub Actions - completely free and no local machine required!

## 🚀 Quick Setup

### 1. Create GitHub Repository

```bash
# Initialize git repository (if not already done)
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: NSE Earnings Analyzer with GitHub Actions"

# Create repository on GitHub (replace YOUR_USERNAME)
gh repo create nse-earnings-analyzer --public --source=. --remote=origin --push

# Or manually:
# 1. Go to github.com/new
# 2. Create repository named "nse-earnings-analyzer"
# 3. Push code:
git remote add origin https://github.com/YOUR_USERNAME/nse-earnings-analyzer.git
git branch -M main
git push -u origin main
```

### 2. Enable GitHub Actions

GitHub Actions is automatically enabled for new repositories. The workflow will:
- ✅ Run daily at 9:00 AM IST (3:30 AM UTC)
- ✅ Can be manually triggered from GitHub UI
- ✅ Saves Excel reports as downloadable artifacts
- ✅ Optionally commits reports to `reports/` folder

### 3. Verify Setup

1. Go to your repository on GitHub
2. Click on **"Actions"** tab
3. You should see **"NSE Daily Earnings Analysis"** workflow
4. Click **"Run workflow"** to test immediately

## 📋 What the Workflow Does

### Daily Automated Run
- **Schedule**: 3:30 AM UTC / 9:00 AM IST
- **Duration**: ~5-10 minutes
- **Cost**: Free (GitHub Actions free tier: 2000 minutes/month)

### Steps Executed
1. ✅ Checks out repository code
2. ✅ Sets up Python 3.11 environment
3. ✅ Installs dependencies (yfinance, pandas, openpyxl, lxml)
4. ✅ Runs earnings analyzer for 30 NSE stocks
5. ✅ Uploads Excel report as artifact (90 days retention)
6. ✅ Optionally commits report to repository
7. ✅ Creates job summary with results

## 📥 Accessing Reports

### Method 1: Download from GitHub Artifacts (Recommended)

1. Go to **Actions** tab in your repository
2. Click on latest **"NSE Daily Earnings Analysis"** run
3. Scroll to **"Artifacts"** section at bottom
4. Download `earnings-report-YYYY-MM-DD.zip`
5. Extract to get Excel file

**Artifacts are kept for 90 days**

### Method 2: Access from Repository (Optional)

If you enabled commit step:
1. Browse to `reports/` folder in repository
2. Download Excel files directly
3. View commit history for daily updates

## 🔧 Configuration

### Change Schedule Time

Edit `.github/workflows/daily-earnings-analysis.yml`:

```yaml
schedule:
  - cron: '30 3 * * *'  # 3:30 AM UTC = 9:00 AM IST
```

**Cron format**: `minute hour day month weekday`

**Examples:**
- `0 0 * * *` - Daily at midnight UTC
- `30 14 * * *` - Daily at 8:00 PM IST (2:30 PM UTC)
- `0 9 * * 1-5` - Weekdays at 9:00 AM UTC
- `0 6,18 * * *` - Twice daily at 6 AM and 6 PM UTC

**Tool**: Use [crontab.guru](https://crontab.guru) to build cron expressions

### Run on Specific Days Only

For earnings season (typically quarterly):

```yaml
schedule:
  # Run during earnings season months
  - cron: '30 3 1-7 1,4,7,10 *'  # First week of Jan, Apr, Jul, Oct
```

### Enable/Disable Auto-Commit

In the workflow file, find:

```yaml
- name: Commit and Push Results (Optional)
  run: |
    ...
  continue-on-error: true
```

**To disable**: Comment out or remove this entire step
**To enable**: Already enabled by default

### Modify Stock List

Edit `nse_earnings_analyzer.py`:

```python
self.nse_stocks = [
    'RELIANCE.NS', 'TCS.NS', 'INFY.NS',
    'YOUR_STOCK.NS',  # Add more stocks here
]
```

Commit and push changes:
```bash
git add nse_earnings_analyzer.py
git commit -m "Update stock list"
git push
```

### Change Lookback Period

Edit `nse_earnings_analyzer.py`:

```python
# In main() function
stocks_with_earnings = analyzer.fetch_recent_earnings(days_back=120)  # Default: 90
```

## 🎮 Manual Trigger

### From GitHub Web UI
1. Go to **Actions** tab
2. Select **"NSE Daily Earnings Analysis"**
3. Click **"Run workflow"** dropdown
4. Click **"Run workflow"** button

### Using GitHub CLI
```bash
gh workflow run "NSE Daily Earnings Analysis"

# Check status
gh run list --workflow="NSE Daily Earnings Analysis"

# View latest run
gh run view
```

### Using API
```bash
curl -X POST \
  -H "Accept: application/vnd.github.v3+json" \
  -H "Authorization: token YOUR_GITHUB_TOKEN" \
  https://api.github.com/repos/YOUR_USERNAME/nse-earnings-analyzer/actions/workflows/daily-earnings-analysis.yml/dispatches \
  -d '{"ref":"main"}'
```

## 📊 Monitoring

### View Run History
1. Go to **Actions** tab
2. See all runs with status (✅ success, ❌ failed)
3. Click any run to see detailed logs

### Email Notifications
GitHub sends email notifications for:
- ❌ Failed workflow runs
- ✅ First successful run after failures

**Configure**: Settings → Notifications → Actions

### Job Summary
Each run creates a summary showing:
- Analysis date
- Generated files
- Success/failure status
- File sizes

## 🐛 Troubleshooting

### Workflow Not Running?

**Check schedule time:**
- GitHub Actions uses UTC timezone
- Convert your local time to UTC
- Verify cron expression is correct

**Check repository settings:**
- Go to Settings → Actions → General
- Ensure "Allow all actions" is enabled

### Workflow Failing?

**View logs:**
1. Go to Actions tab
2. Click failed run
3. Expand each step to see error details

**Common issues:**
- **Rate limiting**: Yahoo Finance API limits (wait and retry)
- **Dependencies**: Check requirements.txt is up to date
- **Network**: Temporary connection issues (will retry next run)

### No Artifacts?

**Check artifact upload step:**
- Verify Excel files were generated
- Check file paths in workflow
- Ensure `NSE_Earnings_Analysis_*.xlsx` exists

### Commits Not Pushing?

**Check permissions:**
1. Settings → Actions → General
2. Scroll to "Workflow permissions"
3. Select "Read and write permissions"
4. Save changes

## 💰 Cost & Limits

### GitHub Actions Free Tier
- ✅ 2,000 minutes/month for public repos
- ✅ 500 MB storage for artifacts
- ✅ Unlimited for public repositories

### This Workflow Usage
- **Time per run**: ~5-10 minutes
- **Daily usage**: 5-10 minutes × 30 days = 150-300 minutes/month
- **Artifact size**: ~50 KB per report
- **Storage**: 50 KB × 90 reports = ~4.5 MB

**✅ Well within free tier limits!**

## 🔒 Security

### Secrets Management
If you need API keys or credentials:

1. Go to Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Add secret (e.g., `API_KEY`)
4. Reference in workflow:
   ```yaml
   env:
     API_KEY: ${{ secrets.API_KEY }}
   ```

### Best Practices
- ✅ Never commit API keys or passwords
- ✅ Use GitHub secrets for sensitive data
- ✅ Review workflow file before pushing
- ✅ Use dependabot for dependency updates

## 📈 Advanced Features

### Matrix Strategy (Multiple Configurations)

```yaml
strategy:
  matrix:
    lookback: [30, 60, 90]

steps:
  - name: Run Analyzer
    run: python nse_earnings_analyzer.py ${{ matrix.lookback }}
```

### Conditional Execution

```yaml
# Only run on weekdays
- name: Run Analyzer
  if: github.event.schedule != '0 0 * * 0,6'
  run: python nse_earnings_analyzer.py
```

### Slack Notifications

```yaml
- name: Notify Slack
  uses: 8398a7/action-slack@v3
  with:
    status: ${{ job.status }}
    webhook_url: ${{ secrets.SLACK_WEBHOOK }}
  if: always()
```

### Email Reports

```yaml
- name: Send Email
  uses: dawidd6/action-send-mail@v3
  with:
    server_address: smtp.gmail.com
    server_port: 465
    username: ${{ secrets.EMAIL_USERNAME }}
    password: ${{ secrets.EMAIL_PASSWORD }}
    subject: Daily NSE Earnings Report
    to: your-email@example.com
    from: GitHub Actions
    attachments: NSE_Earnings_Analysis_*.xlsx
```

## 📚 Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Workflow Syntax](https://docs.github.com/en/actions/reference/workflow-syntax-for-github-actions)
- [Cron Schedule Expressions](https://crontab.guru)
- [GitHub Actions Marketplace](https://github.com/marketplace?type=actions)

## 🔄 Migration from Local Scheduler

If you previously set up local launchd scheduler:

```bash
# Uninstall local scheduler
./uninstall_scheduler.sh

# Or manually
launchctl unload ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
rm ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
```

GitHub Actions will now handle all scheduling.

## ✅ Checklist

- [ ] Repository created on GitHub
- [ ] Code pushed to repository
- [ ] Workflow file in `.github/workflows/`
- [ ] Actions enabled in repository settings
- [ ] Workflow permissions set to "Read and write"
- [ ] Manual test run successful
- [ ] Artifacts downloadable
- [ ] Schedule time configured correctly
- [ ] Email notifications configured

## 🎉 Success!

Your NSE Earnings Analyzer is now running automatically in the cloud!

- ✅ No local machine needed
- ✅ Runs even when computer is off
- ✅ Free with GitHub
- ✅ Accessible from anywhere
- ✅ Version controlled
- ✅ Built-in logging

**Next scheduled run**: Check Actions tab for countdown

---

**Need Help?** Open an issue in your repository or check GitHub Actions logs for debugging.
