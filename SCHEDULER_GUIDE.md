# NSE Earnings Analyzer - Daily Scheduler Guide

This guide explains how to set up and manage the daily automated runs of the NSE Earnings Analyzer.

## Quick Start (Recommended)

Use the interactive setup script for easy installation:

```bash
./setup_scheduler.sh
```

This will show a menu with options to:
1. Install daily scheduler
2. Uninstall scheduler
3. Check status
4. Run analyzer now (test)
5. View recent logs
6. Change schedule time

## What Happens When You Schedule?

Once installed, the analyzer will:
- ✅ Run automatically every day at 9:00 AM (configurable)
- ✅ Check all NSE stocks for recent quarterly earnings
- ✅ Generate a timestamped Excel file with analysis
- ✅ Log all output to the `logs` directory
- ✅ Send a macOS notification when complete
- ✅ Auto-cleanup logs older than 30 days

## Installation Methods

### Method 1: Interactive Setup (Easiest)

```bash
cd /Users/manishkumar/Documents/learning/22-May-2026-FundamentalAnalysis
./setup_scheduler.sh
# Choose option 1 to install
```

### Method 2: Manual Installation

```bash
# 1. Create logs directory
mkdir -p logs

# 2. Copy plist to LaunchAgents
cp com.nse.earnings.analyzer.plist ~/Library/LaunchAgents/

# 3. Load the scheduler
launchctl load ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist

# 4. Verify it's loaded
launchctl list | grep earnings
```

## Management Commands

### Check Status
```bash
launchctl list | grep com.nse.earnings.analyzer
```
If you see the job listed, it's active.

### View Current Schedule
```bash
cat ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist | grep -A 2 "StartCalendarInterval"
```

### Unload (Disable)
```bash
launchctl unload ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
```

### Reload (After Changes)
```bash
launchctl unload ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
launchctl load ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
```

### Remove Completely
```bash
launchctl unload ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
rm ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
```

## Customizing Schedule Time

### Option 1: Using Setup Script
```bash
./setup_scheduler.sh
# Choose option 6 to change time
```

### Option 2: Edit Plist Manually

Edit `com.nse.earnings.analyzer.plist` and change:

```xml
<key>StartCalendarInterval</key>
<dict>
    <key>Hour</key>
    <integer>9</integer>      <!-- Change this (0-23) -->
    <key>Minute</key>
    <integer>0</integer>      <!-- Change this (0-59) -->
</dict>
```

Then reload:
```bash
cp com.nse.earnings.analyzer.plist ~/Library/LaunchAgents/
launchctl unload ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
launchctl load ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
```

## Advanced Scheduling Options

### Run Multiple Times Per Day

To run at 9 AM and 6 PM, replace `StartCalendarInterval` with:

```xml
<key>StartCalendarInterval</key>
<array>
    <dict>
        <key>Hour</key>
        <integer>9</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
    <dict>
        <key>Hour</key>
        <integer>18</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
</array>
```

### Run Only on Weekdays

Add this to the plist:

```xml
<key>StartCalendarInterval</key>
<dict>
    <key>Weekday</key>
    <integer>1-5</integer>  <!-- Monday to Friday -->
    <key>Hour</key>
    <integer>9</integer>
    <key>Minute</key>
    <integer>0</integer>
</dict>
```

### Run on Specific Day of Month

```xml
<key>StartCalendarInterval</key>
<dict>
    <key>Day</key>
    <integer>1</integer>    <!-- 1st of every month -->
    <key>Hour</key>
    <integer>9</integer>
    <key>Minute</key>
    <integer>0</integer>
</dict>
```

## Monitoring & Logs

### Log Locations

1. **Application logs**: `logs/earnings_analyzer_YYYYMMDD_HHMMSS.log`
   - Detailed output from each run
   - Includes stock processing status
   - Error messages and warnings

2. **Launchd logs**:
   - `logs/launchd_stdout.log` - Standard output
   - `logs/launchd_stderr.log` - Error output

### View Recent Logs

```bash
# Using setup script
./setup_scheduler.sh
# Choose option 5

# Or manually
ls -lht logs/
tail -50 logs/earnings_analyzer_*.log | tail -1
```

### Monitor Real-Time

```bash
tail -f logs/launchd_stdout.log
```

## Notifications

The scheduler sends macOS notifications:
- ✅ **Success**: "NSE Earnings analysis completed successfully"
- ❌ **Failure**: "NSE Earnings analysis failed. Check logs."

To disable notifications, edit `run_earnings_analyzer.sh` and remove the `osascript` commands.

## Output Files

Each run creates:
- **Excel file**: `NSE_Earnings_Analysis_YYYYMMDD_HHMMSS.xlsx`
- **Log file**: `logs/earnings_analyzer_YYYYMMDD_HHMMSS.log`

Files are organized by timestamp, so you can track historical runs.

## Troubleshooting

### Job Not Running

1. **Check if loaded:**
   ```bash
   launchctl list | grep earnings
   ```

2. **Check logs for errors:**
   ```bash
   cat logs/launchd_stderr.log
   ```

3. **Test manually:**
   ```bash
   ./run_earnings_analyzer.sh
   ```

4. **Verify paths in plist:**
   - Make sure all paths are absolute
   - Check that virtual environment exists

### Permission Denied

```bash
chmod +x run_earnings_analyzer.sh
chmod +x setup_scheduler.sh
```

### Virtual Environment Issues

```bash
# Recreate venv if needed
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Scheduler Not Starting After Reboot

This is expected - launchd should auto-start. If not:
```bash
launchctl load ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
```

## Best Practices

1. **Run Time**: Schedule for early morning (9 AM) after market close in India
2. **Backup**: Keep old Excel files for historical tracking
3. **Monitoring**: Check logs weekly to ensure successful runs
4. **Testing**: Run manually first to verify everything works
5. **Updates**: If you update the Python script, test manually before relying on scheduled runs

## Uninstalling

### Complete Removal

```bash
# Stop and remove scheduler
launchctl unload ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist
rm ~/Library/LaunchAgents/com.nse.earnings.analyzer.plist

# Optional: Remove logs and output
rm -rf logs/
rm NSE_Earnings_Analysis_*.xlsx

# Optional: Remove virtual environment
rm -rf venv/
```

## Integration with Other Tools

### Email Reports

Add to `run_earnings_analyzer.sh` (requires mail setup):

```bash
# After analysis runs
if [ $EXIT_CODE -eq 0 ]; then
    echo "Earnings analysis attached" | mail -s "NSE Earnings Report" \
        -a "NSE_Earnings_Analysis_$(date +%Y%m%d)*.xlsx" \
        your-email@example.com
fi
```

### Cloud Backup

Add to `run_earnings_analyzer.sh`:

```bash
# Upload to cloud storage (example with rclone)
if [ $EXIT_CODE -eq 0 ]; then
    rclone copy NSE_Earnings_Analysis_*.xlsx remote:earnings-reports/
fi
```

### Slack Notifications

```bash
# Send to Slack webhook
if [ $EXIT_CODE -eq 0 ]; then
    curl -X POST -H 'Content-type: application/json' \
        --data '{"text":"Earnings analysis completed"}' \
        YOUR_SLACK_WEBHOOK_URL
fi
```

## FAQ

**Q: Will this work if my Mac is asleep?**
A: No, the Mac must be awake. Consider adjusting the time or using `pmset` to wake the Mac.

**Q: What if I don't have internet when scheduled?**
A: The job will fail. It will run again at the next scheduled time.

**Q: Does this use a lot of resources?**
A: No, it's a lightweight process. Nice value of 10 ensures it runs at lower priority.

**Q: Can I run multiple analyzers with different stock lists?**
A: Yes, create duplicate files with different labels and stock lists.

**Q: How do I know if a new stock reported earnings?**
A: Check the Excel file - new stocks will appear if they reported within the lookback period.

## Support

For issues:
1. Check logs: `logs/earnings_analyzer_*.log`
2. Test manually: `./run_earnings_analyzer.sh`
3. Verify installation: `./setup_scheduler.sh` (option 3)

---

**Last Updated:** May 22, 2026
**Version:** 1.0
