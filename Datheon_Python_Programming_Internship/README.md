# Datheon Python Programming Internship

This repository contains two Python programming projects.

## Task 1: Console Hangman

An interactive console game that chooses a word at random. Players guess one letter at a time and have six chances.

Run it with:

```text
python Task1_Hangman_Console/hangman.py
```

## Task 2: Stock Portfolio Performance Tracker

A console program that calculates portfolio values and gain or loss, then records results in a CSV file.

Run it with:

```text
python Task2_Stock_Portfolio_Tracker/portfolio.py
```

The tracker reads example prices from `sample_prices.csv`. These are sample values, not live market prices.

## Project structure

```text
Datheon_Python_Programming_Internship/
├── README.md
├── Task1_Hangman_Console/
│   └── hangman.py
└── Task2_Stock_Portfolio_Tracker/
    ├── README.md
    ├── portfolio.py
    ├── sample_prices.csv
    └── portfolio_summary.csv
```

`portfolio_summary.csv` is generated when the tracker runs; it may not be present before the first run.