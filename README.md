# Stock Portfolio Performance Report Generator

## Overview

This Python application reads stock holdings from a CSV file,
retrieves stock prices using the Alpha Vantage API, and generates
a portfolio performance report.

## Features

- Reads portfolio holdings from CSV files.
- Retrieves stock prices from Alpha Vantage.
- Calculates book value, market value, gain or loss,
  and percentage change.
- Skips invalid stock symbols and displays a warning.
- Generates a CSV performance report.
- Handles API rate limit responses.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
pip install .
```

## API Key

Register for a free API key on the Alpha Vantage website.

Set the API key in PowerShell:

```powershell
$env:ALPHA_VANTAGE_API_KEY = "your_api_key"
```

Never commit your actual API key to GitHub.

## Input CSV Example

```csv
symbol,units,cost
AAPL,10,150.00
MSFT,5,200.00
```

## Usage

```bash
portfolio_report --source portfolio.csv --target report.csv
```

## Calculations

- Book Value = units * cost
- Market Value = units * latest_price
- Gain/Loss = market_value - book_value
- Change = gain_loss / book_value

Change is represented as a decimal.

## Testing

Run all tests using:

```bash
python -m pytest -v
```

The tests use pytest, tmp_path, and requests-mock.
No live API requests are required during testing.

## Development

The application was developed using Test-Driven Development
(TDD). GitHub Actions automatically runs the tests whenever
changes are pushed to the repository.