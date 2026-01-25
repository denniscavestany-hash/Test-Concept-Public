#!/usr/bin/env python3
"""
ASX Stock Price Agent
Retrieves the most recent previous trading day's closing price for ASX stocks.
"""

import re
import sys
import logging
from datetime import datetime
try:
    import yfinance as yf
    # Suppress yfinance logging output for cleaner user experience
    logging.getLogger('yfinance').setLevel(logging.CRITICAL)
except ImportError:
    print("Error: yfinance library not installed. Please run: pip install yfinance")
    sys.exit(1)

# Constants
HISTORICAL_PERIOD = "5d"  # Fetch last 5 days to ensure we capture the most recent trading day


def validate_asx_code(code):
    """
    Validate ASX stock code format.
    ASX codes are 3 letters for ordinary shares, but can be 4-6 letters
    for special securities (options, rights, hybrids, preference shares, etc.).
    
    Args:
        code: Stock code string to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not code:
        return False
    # ASX codes are 1-6 uppercase letters (no numbers or special characters)
    pattern = r'^[A-Z]{1,6}$'
    return bool(re.match(pattern, code.upper()))


def get_asx_closing_price(stock_code):
    """
    Retrieve the most recent closing price for an ASX stock.
    
    Args:
        stock_code: ASX stock code (e.g., BHP, CBA, CSL)
        
    Returns:
        dict: Dictionary containing 'code', 'date', 'price', and 'currency'
        None: If data cannot be retrieved
    """
    # Validate input
    if not validate_asx_code(stock_code):
        print(f"Error: Invalid ASX stock code '{stock_code}'", file=sys.stderr)
        return None
    
    # Yahoo Finance requires .AX suffix for ASX stocks
    ticker_symbol = f"{stock_code.upper()}.AX"
    
    try:
        # Create ticker object
        ticker = yf.Ticker(ticker_symbol)
        
        # Get historical data (last 5 days to ensure we get the most recent trading day)
        hist = ticker.history(period=HISTORICAL_PERIOD)
        
        if hist.empty:
            return None
            
        # Get the most recent trading day
        last_date = hist.index[-1]
        last_close = hist['Close'].iloc[-1]
        
        # Get currency from ticker info (with fallback to AUD)
        currency = 'AUD'  # Default for ASX stocks
        try:
            info = ticker.info
            if info and 'currency' in info:
                currency = info.get('currency', 'AUD')
        except Exception:
            # If ticker.info fails, use default currency
            pass
        
        return {
            'code': stock_code.upper(),
            'date': last_date.strftime('%Y-%m-%d'),
            'price': round(last_close, 2),
            'currency': currency
        }
        
    except Exception as e:
        print(f"Error retrieving data: {e}", file=sys.stderr)
        return None


def display_result(result):
    """
    Display the stock price result in a formatted manner.
    
    Args:
        result: Dictionary containing stock price data
    """
    print("\n" + "="*50)
    print("ASX STOCK PRICE INFORMATION")
    print("="*50)
    print(f"ASX Code: {result['code']}")
    print(f"Date: {result['date']}")
    print(f"Previous Close: ${result['price']} {result['currency']}")
    print("="*50 + "\n")


def main():
    """
    Main function to run the ASX Stock Price agent.
    """
    print("ASX Stock Price Lookup Agent")
    print("-" * 50)
    
    # Prompt user for stock code
    while True:
        stock_code = input("\nEnter ASX stock code (e.g., BHP, CBA, CSL) or 'quit' to exit: ").strip()
        
        if stock_code.lower() == 'quit':
            print("Exiting. Goodbye!")
            break
            
        # Validate input
        if not validate_asx_code(stock_code):
            print("❌ Invalid ASX code format. Please enter 1-6 uppercase letters (e.g., BHP, CBA, CSL, WOWHA)")
            continue
            
        print(f"\n⏳ Fetching data for {stock_code.upper()}...")
        
        # Get stock price
        result = get_asx_closing_price(stock_code)
        
        if result:
            display_result(result)
        else:
            print(f"❌ Unable to retrieve data for {stock_code.upper()}. Please check the stock code and try again.")


if __name__ == "__main__":
    main()
