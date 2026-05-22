#!/usr/bin/env python3
"""
Quick verification of NSE stock list file
"""

import json
import os

def verify_stock_list():
    """Verify the stock list file"""
    print("=" * 70)
    print("NSE STOCK LIST VERIFICATION")
    print("=" * 70)
    print()

    filename = 'nse_stocks_list.json'

    # Check if file exists
    if not os.path.exists(filename):
        print(f"❌ ERROR: {filename} not found!")
        print("   Run: python3 fetch_nse_stocks_list.py")
        return False

    print(f"✅ File exists: {filename}")

    # Check file size
    file_size = os.path.getsize(filename)
    print(f"✅ File size: {file_size:,} bytes ({file_size/1024:.1f} KB)")

    # Load and validate JSON
    try:
        with open(filename, 'r') as f:
            data = json.load(f)

        print("✅ Valid JSON format")

        # Check required fields
        if 'stocks' not in data:
            print("❌ ERROR: 'stocks' field missing")
            return False

        if 'total_stocks' not in data:
            print("❌ ERROR: 'total_stocks' field missing")
            return False

        if 'last_updated' not in data:
            print("❌ ERROR: 'last_updated' field missing")
            return False

        stocks = data['stocks']
        total = data['total_stocks']
        updated = data['last_updated']

        print(f"✅ Total stocks: {total:,}")
        print(f"✅ Actual stocks: {len(stocks):,}")
        print(f"✅ Last updated: {updated}")

        # Verify count matches
        if len(stocks) != total:
            print(f"⚠️  WARNING: Count mismatch! Listed {total} but found {len(stocks)}")

        # Check format (should be SYMBOL.NS)
        sample_stocks = stocks[:5]
        print(f"\n✅ Sample stocks:")
        for stock in sample_stocks:
            print(f"   - {stock}")
            if not stock.endswith('.NS'):
                print(f"   ⚠️  WARNING: {stock} doesn't end with .NS")

        # Check for duplicates
        unique_stocks = set(stocks)
        if len(unique_stocks) != len(stocks):
            duplicates = len(stocks) - len(unique_stocks)
            print(f"\n⚠️  WARNING: Found {duplicates} duplicate stocks")
        else:
            print(f"\n✅ No duplicates found")

        print()
        print("=" * 70)
        print("✅ STOCK LIST VERIFIED SUCCESSFULLY")
        print("=" * 70)
        print()
        print(f"The analyzer will use {total:,} stocks as fallback when NSE API fails")
        print()

        return True

    except json.JSONDecodeError as e:
        print(f"❌ ERROR: Invalid JSON - {e}")
        return False
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    success = verify_stock_list()
    exit(0 if success else 1)
