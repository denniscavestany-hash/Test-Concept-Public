# ASX Stock Price Agent

An autonomous assistant designed to retrieve Australian Stock Exchange (ASX) market data.

## Features

- 📊 Retrieve the most recent previous trading day's closing price for ASX stocks
- ✅ Validate ASX stock codes (1-3 letter format)
- 🔄 Automatically handles weekends and public holidays
- 🌐 Uses Yahoo Finance API for reliable market data

## Requirements

- Python 3.7 or higher
- yfinance library (automatically installed via requirements.txt)

## Installation

1. Run the setup script to install dependencies:
```bash
./scripts/setup.sh
```

Or manually install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode

Run the agent interactively:
```bash
python3 src/asx_stock_price.py
```

The agent will prompt you to enter an ASX stock code. Some examples:
- **BHP** - BHP Group Limited (mining)
- **CBA** - Commonwealth Bank of Australia
- **CSL** - CSL Limited (biotechnology)
- **WBC** - Westpac Banking Corporation
- **ANZ** - ANZ Banking Group

### Example Session

```
ASX Stock Price Lookup Agent
--------------------------------------------------

Enter ASX stock code (e.g., BHP, CBA, CSL) or 'quit' to exit: BHP

⏳ Fetching data for BHP...

==================================================
ASX STOCK PRICE INFORMATION
==================================================
ASX Code: BHP
Date: 2024-01-25
Closing Price: $45.23 AUD
==================================================

Enter ASX stock code (e.g., BHP, CBA, CSL) or 'quit' to exit: quit
Exiting. Goodbye!
```

### Programmatic Usage

You can also import and use the functions in your own code:

```python
from src.asx_stock_price import get_asx_closing_price, validate_asx_code

# Validate a stock code
if validate_asx_code("BHP"):
    # Get closing price
    result = get_asx_closing_price("BHP")
    if result:
        print(f"{result['code']}: ${result['price']} on {result['date']}")
```

## Output Format

The agent displays results in the following format:

```
ASX Code: <stock_code>
Date: <YYYY-MM-DD>
Closing Price: $<price> <currency>
```

## Testing

Run the test suite:
```bash
./scripts/test.sh
```

Or run tests directly:
```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

## How It Works

1. **Input Validation**: Ensures the stock code matches the ASX format (1-3 uppercase letters)
2. **Data Retrieval**: Queries Yahoo Finance API with the `.AX` suffix for ASX stocks
3. **Trading Day Logic**: Fetches the last 5 days of data to ensure the most recent trading day is captured
4. **Display**: Formats and presents the closing price, date, and currency

## API Data Source

This agent uses the Yahoo Finance API via the `yfinance` Python library to retrieve stock data. The data includes:
- Historical price data
- Currency information (typically AUD for ASX stocks)
- Trading dates (automatically excludes weekends and holidays)

## Error Handling

The agent handles various error cases:
- Invalid stock code format
- Network connectivity issues
- Stock code not found
- API rate limiting or service unavailable

## License

See LICENSE file for details.
