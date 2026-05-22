#!/usr/bin/env python3
"""
Fetch Complete NSE Stock List
Downloads all NSE-listed stocks and saves to a file for fallback use
"""

import requests
import json
import time
from bs4 import BeautifulSoup

def fetch_nse_equity_list():
    """Fetch complete list of NSE stocks from multiple sources"""
    print("=" * 70)
    print("FETCHING COMPLETE NSE STOCK LIST")
    print("=" * 70)
    print()

    all_stocks = set()
    session = requests.Session()

    # Headers to mimic browser
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
    }

    # Initialize session with NSE
    try:
        print("1️⃣  Initializing NSE session...")
        session.get('https://www.nseindia.com', headers=headers, timeout=10)
        time.sleep(2)
        print("   ✓ Session initialized\n")
    except Exception as e:
        print(f"   ⚠ Warning: {e}\n")

    # Method 1: NSE Equity Master List API
    print("2️⃣  Fetching from NSE Equity Master List...")
    try:
        url = 'https://www.nseindia.com/api/equity-stockIndices?index=SECURITIES%20IN%20F%26O'
        response = session.get(url, headers=headers, timeout=15)

        if response.status_code == 200:
            data = response.json()
            if 'data' in data:
                for item in data['data']:
                    symbol = item.get('symbol', '').strip()
                    if symbol and symbol != 'NIFTY 50':
                        all_stocks.add(symbol)

        print(f"   ✓ Found {len(all_stocks)} stocks from F&O list\n")
        time.sleep(2)
    except Exception as e:
        print(f"   ⚠ Error: {str(e)[:50]}\n")

    # Method 2: All Equity Symbols
    print("3️⃣  Fetching all equity symbols...")
    try:
        url = 'https://www.nseindia.com/api/master-quote'
        response = session.get(url, headers=headers, timeout=15)

        if response.status_code == 200:
            data = response.json()
            # Extract symbols from various indices
            for key in data:
                if isinstance(data[key], list):
                    for item in data[key]:
                        if isinstance(item, dict):
                            symbol = item.get('symbol', '').strip()
                            if symbol:
                                all_stocks.add(symbol)

        print(f"   ✓ Total stocks now: {len(all_stocks)}\n")
        time.sleep(2)
    except Exception as e:
        print(f"   ⚠ Error: {str(e)[:50]}\n")

    # Method 3: All Indices constituents
    print("4️⃣  Fetching from major indices...")
    indices = [
        'NIFTY%2050',
        'NIFTY%20NEXT%2050',
        'NIFTY%20100',
        'NIFTY%20200',
        'NIFTY%20500',
        'NIFTY%20MIDCAP%20100',
        'NIFTY%20MIDCAP%20150',
        'NIFTY%20SMALLCAP%20100',
        'NIFTY%20SMALLCAP%20250',
        'NIFTY%20MIDSMALLCAP%20400',
        'NIFTY%20LARGEMIDCAP%20250',
    ]

    for idx, index_name in enumerate(indices, 1):
        try:
            url = f'https://www.nseindia.com/api/equity-stockIndices?index={index_name}'
            response = session.get(url, headers=headers, timeout=15)

            if response.status_code == 200:
                data = response.json()
                if 'data' in data:
                    for item in data['data']:
                        symbol = item.get('symbol', '').strip()
                        if symbol and not symbol.startswith('NIFTY'):
                            all_stocks.add(symbol)

            print(f"   ✓ Processed index {idx}/{len(indices)} - Total: {len(all_stocks)}")
            time.sleep(1)
        except Exception as e:
            print(f"   ⚠ Error with index {idx}: {str(e)[:30]}")
            continue

    print(f"\n   ✓ Total stocks from indices: {len(all_stocks)}\n")

    # Method 4: Get full equity list from NSE archives
    print("5️⃣  Fetching complete equity list from NSE archives...")
    try:
        # NSE provides equity list in CSV format
        url = 'https://archives.nseindia.com/content/equities/EQUITY_L.csv'
        response = session.get(url, headers=headers, timeout=15)

        if response.status_code == 200:
            lines = response.text.strip().split('\n')
            # Skip header
            for line in lines[1:]:
                parts = line.split(',')
                if len(parts) > 0:
                    symbol = parts[0].strip().strip('"')
                    if symbol and symbol != 'SYMBOL':
                        all_stocks.add(symbol)

        print(f"   ✓ Total stocks now: {len(all_stocks)}\n")
    except Exception as e:
        print(f"   ⚠ Error: {str(e)[:50]}\n")

    # Method 5: Corporate actions list (comprehensive source)
    print("6️⃣  Fetching from corporate actions database...")
    try:
        url = 'https://www.nseindia.com/api/corporates-corporateActions?index=equities'
        response = session.get(url, headers=headers, timeout=15)

        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                for item in data:
                    symbol = item.get('symbol', '').strip()
                    if symbol:
                        all_stocks.add(symbol)
            elif isinstance(data, dict) and 'data' in data:
                for item in data['data']:
                    symbol = item.get('symbol', '').strip()
                    if symbol:
                        all_stocks.add(symbol)

        print(f"   ✓ Total stocks now: {len(all_stocks)}\n")
    except Exception as e:
        print(f"   ⚠ Error: {str(e)[:50]}\n")

    # Convert to Yahoo Finance format and sort
    stock_list = sorted([f"{symbol}.NS" for symbol in all_stocks])

    return stock_list

def save_stock_list(stocks, filename='nse_stocks_list.json'):
    """Save stock list to JSON file"""
    data = {
        'last_updated': time.strftime('%Y-%m-%d %H:%M:%S'),
        'total_stocks': len(stocks),
        'stocks': stocks
    }

    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

    print(f"💾 Saved {len(stocks)} stocks to {filename}")

def main():
    stocks = fetch_nse_equity_list()

    print("=" * 70)
    print(f"✅ SUCCESSFULLY FETCHED {len(stocks)} NSE STOCKS")
    print("=" * 70)
    print()

    if stocks:
        print("Sample stocks:")
        for stock in stocks[:20]:
            print(f"  - {stock}")
        if len(stocks) > 20:
            print(f"  ... and {len(stocks) - 20} more")
        print()

        # Save to file
        save_stock_list(stocks)

        print()
        print("✅ Stock list file created successfully!")
        print("   This file will be used as fallback when NSE API is unavailable")
        print()
    else:
        print("⚠️  No stocks fetched. Please check your internet connection and try again.")

if __name__ == "__main__":
    main()
