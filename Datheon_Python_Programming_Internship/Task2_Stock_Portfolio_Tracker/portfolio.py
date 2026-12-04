import csv
from datetime import datetime
from pathlib import Path


PRICE_FILE = Path(__file__).with_name("sample_prices.csv")
SUMMARY_FILE = Path(__file__).with_name("portfolio_summary.csv")


def load_prices():
    prices = {}

    with PRICE_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            ticker = row["ticker"].strip().upper()
            price = float(row["current_price"])
            prices[ticker] = price

    return prices


def get_positive_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number > 0:
                return number
            print("Enter a number greater than zero.")
        except ValueError:
            print("Please enter a number, such as 12 or 12.50.")


def get_holding_count():
    while True:
        try:
            count = int(input("How many stocks do you want to track? "))
            if count > 0:
                return count
            print("Enter at least 1.")
        except ValueError:
            print("Please enter a whole number.")


def main():
    try:
        prices = load_prices()
    except FileNotFoundError:
        print("I couldn't find sample_prices.csv beside portfolio.py.")
        return
    except (KeyError, ValueError):
        print("Check that sample_prices.csv has ticker and current_price columns.")
        return

    if not prices:
        print("There are no stock prices in sample_prices.csv.")
        return

    print("Stock Portfolio Performance Tracker")
    print("Available tickers:", ", ".join(prices))
    print("These are sample prices for practice, not live market prices.\n")

    holdings = []
    count = get_holding_count()

    for number in range(1, count + 1):
        print(f"\nStock {number}")

        while True:
            ticker = input("Ticker symbol: ").strip().upper()

            if ticker in prices:
                break

            print("That ticker isn't in sample_prices.csv.")
            print("Available tickers:", ", ".join(prices))

        buy_price = get_positive_number("Your buy price per share: ")
        shares = get_positive_number("Number of shares: ")
        current_price = prices[ticker]

        invested_value = buy_price * shares
        market_value = current_price * shares
        gain_loss = market_value - invested_value
        gain_loss_percent = gain_loss / invested_value * 100

        holdings.append({
            "ticker": ticker,
            "shares": shares,
            "buy_price": buy_price,
            "current_price": current_price,
            "invested_value": invested_value,
            "market_value": market_value,
            "gain_loss": gain_loss,
            "gain_loss_percent": gain_loss_percent,
        })

    total_invested = sum(item["invested_value"] for item in holdings)
    total_market_value = sum(item["market_value"] for item in holdings)
    total_gain_loss = total_market_value - total_invested
    total_gain_loss_percent = total_gain_loss / total_invested * 100

    print("\nPortfolio summary")
    print("-" * 72)
    print(
        f"{'Ticker':<12}{'Shares':>10}{'Buy price':>14}"
        f"{'Sample price':>16}{'Gain/loss':>16}"
    )
    print("-" * 72)

    for item in holdings:
        print(
            f"{item['ticker']:<12}"
            f"{item['shares']:>10.2f}"
            f"{item['buy_price']:>14.2f}"
            f"{item['current_price']:>16.2f}"
            f"{item['gain_loss']:>16.2f}"
        )

    print("-" * 72)
    print(f"Total invested:  {total_invested:.2f}")
    print(f"Portfolio value: {total_market_value:.2f}")
    print(
        f"Total gain/loss: {total_gain_loss:.2f} "
        f"({total_gain_loss_percent:.2f}%)"
    )

    fieldnames = [
        "run_time",
        "ticker",
        "shares",
        "buy_price",
        "current_price",
        "invested_value",
        "market_value",
        "gain_loss",
        "gain_loss_percent",
    ]

    run_time = datetime.now().astimezone().isoformat(timespec="seconds")
    file_exists = SUMMARY_FILE.exists() and SUMMARY_FILE.stat().st_size > 0

    with SUMMARY_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        for item in holdings:
            writer.writerow({"run_time": run_time, **item})

        writer.writerow({
            "run_time": run_time,
            "ticker": "TOTAL",
            "shares": "",
            "buy_price": "",
            "current_price": "",
            "invested_value": total_invested,
            "market_value": total_market_value,
            "gain_loss": total_gain_loss,
            "gain_loss_percent": total_gain_loss_percent,
        })

    print(f"\nSaved this run to {SUMMARY_FILE.name}")


if __name__ == "__main__":
    main()