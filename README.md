# Opencode Test - Bollinger Bands Strategy

This project demonstrates how to implement a Bollinger Bands trading strategy using NautilusTrader with yfinance data.

## Features

- **Bollinger Bands Strategy**: A mean-reversion strategy using 20-day window and 2 standard deviations
- **Data Source**: yfinance (free Yahoo Finance API)
- **Python Version**: 3.12
- **Trading Framework**: NautilusTrader 1.216.0

## Installation

```bash
cd /app/data/coder/opencode-test
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Run backtest with default parameters (SPY, 20-day window, 2 std dev)
python run_backtest.py

# Customize parameters
python run_backtest.py --symbol AAPL --window 50 --std-dev 2.5

# Options:
# --symbol TEXT     Trading symbol (default: SPY)
# --window INTEGER  Bollinger Bands window period (default: 20)
# --std-dev FLOAT   Standard deviation multiplier (default: 2.0)
# --start-date TEXT Start date in YYYY-MM-DD format
```

## Strategy Logic

The Bollinger Bands strategy uses:

1. **20-day moving average** as the middle band
2. **±2 standard deviations** as upper and lower bands

**Buy Signal**: Price falls below the lower band (oversold condition)
**Sell Signal**: Price rises above the upper band (overbought condition)

## Files

- `bollinger_strategy.py` - Strategy implementation
- `run_backtest.py` - Backtest execution script
- `smoke_test.py` - Installation verification
- `spy_data.csv` - Sample SPY data (generated at runtime)

## Repository

https://github.com/hanwenice/opencode-test
