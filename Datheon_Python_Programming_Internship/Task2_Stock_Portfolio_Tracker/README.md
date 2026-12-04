# Stock Portfolio Performance Tracker

A Python console program that calculates the value and gain or loss of sample stock holdings.

## Features

- Enter ticker symbols, buy prices, and share quantities.
- Calculate each holding’s invested value, sample market value, and gain or loss.
- Calculate totals for the portfolio.
- Append each run to `portfolio_summary.csv`.

## Run the program

Make sure Python is installed, then run:

```text
python portfolio.py
```

## Price data

The program reads ticker symbols and example prices from `sample_prices.csv`. These are sample values for practicing; they are not live market prices or investment advice.

The CSV should have these columns:

```csv
ticker,current_price
AAPL,190.00
MSFT,420.00
NVDA,120.00
```

## Project files

- `portfolio.py` — program code
- `sample_prices.csv` — example ticker prices
- `portfolio_summary.csv` — results recorded by the program