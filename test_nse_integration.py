#!/usr/bin/env python3
"""
Quick test script for NSE integration
Tests if NSE website data fetching is working correctly
"""

from nse_earnings_analyzer import NSEEarningsAnalyzer
from datetime import datetime

def test_nse_integration():
    """Test NSE data fetching"""
    print("=" * 70)
    print("NSE INTEGRATION TEST")
    print("=" * 70)
    print()

    # Test 1: NSE API enabled
    print("Test 1: Testing NSE API integration...")
    print("-" * 70)
    analyzer = NSEEarningsAnalyzer(use_nse_api=True, tracking_file='test_tracking.json')

    try:
        stocks = analyzer.fetch_nse_results_calendar(days_back=30)

        if stocks:
            print(f"\n✅ SUCCESS: NSE integration working!")
            print(f"   Found {len(stocks)} stocks with recent earnings")
            print(f"\n   Sample stocks:")
            for stock in stocks[:10]:
                print(f"   - {stock}")
            if len(stocks) > 10:
                print(f"   ... and {len(stocks) - 10} more")
        else:
            print("\n⚠️  WARNING: NSE API returned no results")
            print("   This may be normal if:")
            print("   - No earnings in the last 30 days")
            print("   - NSE website structure changed")
            print("   - Temporary network issues")
            print("\n   Fallback list will be used automatically")

    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print("   Fallback list will be used automatically")

    print("\n" + "=" * 70)

    # Test 2: Fallback mode
    print("\nTest 2: Testing fallback mode...")
    print("-" * 70)
    analyzer_fallback = NSEEarningsAnalyzer(use_nse_api=False, tracking_file='test_tracking.json')
    print(f"\n✅ Fallback list loaded: {len(analyzer_fallback.fallback_stocks)} stocks")
    print(f"   Sample stocks:")
    for stock in analyzer_fallback.fallback_stocks[:5]:
        print(f"   - {stock}")

    print("\n" + "=" * 70)
    print("TESTS COMPLETED")
    print("=" * 70)
    print()
    print("Next steps:")
    print("1. If NSE integration is working, run: python nse_earnings_analyzer.py")
    print("2. If NSE API failed, the analyzer will use fallback list automatically")
    print("3. Check NSE_INTEGRATION_GUIDE.md for troubleshooting")
    print()

if __name__ == "__main__":
    test_nse_integration()
