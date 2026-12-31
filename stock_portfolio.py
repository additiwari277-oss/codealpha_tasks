"""Console stock portfolio tracker using built-in sample prices.

Prices are fixed examples, not live market data. Run this module with
``python stock_portfolio.py`` to enter share quantities and see their value.
"""

from typing import Callable, Dict, Mapping


STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 420.0,
    "AMZN": 185.0,
}


def calculate_total(holdings: Mapping[str, int]) -> float:
    """Calculate a portfolio total from ticker-to-share-count entries.

    Ticker symbols are matched case-insensitively. Unknown symbols and negative
    quantities raise ``ValueError``; zero quantities are allowed.
    """
    total = 0.0
    for symbol, quantity in holdings.items():
        ticker = symbol.strip().upper()
        if ticker not in STOCK_PRICES:
            raise ValueError("Unknown stock symbol: " + symbol)
        if quantity < 0:
            raise ValueError("Quantity cannot be negative: " + ticker)
        total += STOCK_PRICES[ticker] * quantity
    return total


def collect_holdings(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> Dict[str, int]:
    """Prompt until ``done`` is entered and return the collected share counts.

    Invalid symbols, non-integer quantities, and quantities less than one are
    explained to the user and prompted again. Re-entering a ticker adds shares
    to its existing quantity.
    """
    holdings = {}
    available = ", ".join(STOCK_PRICES)
    output_fn("Available stocks: " + available)

    while True:
        symbol = input_fn("Stock symbol (or 'done' to finish): ").strip().upper()
        if symbol == "DONE":
            return holdings
        if symbol not in STOCK_PRICES:
            output_fn("Unknown stock. Choose one of: " + available)
            continue

        try:
            quantity = int(input_fn("Quantity of " + symbol + ": ").strip())
        except ValueError:
            output_fn("Please enter a whole-number quantity.")
            continue
        if quantity <= 0:
            output_fn("Quantity must be greater than zero.")
            continue
        holdings[symbol] = holdings.get(symbol, 0) + quantity

        while True:
            answer = input_fn("Would you like to buy another stock? (y/n): ").strip().upper()
            if answer in ("Y", "YES"):
                break
            if answer in ("N", "NO"):
                return holdings
            output_fn("Please enter 'y' or 'n'.")


def main() -> None:
    """Collect holdings and print each position and the total value."""
    holdings = collect_holdings()
    if not holdings:
        print("No stocks were added.")
        return

    print("\nPortfolio:")
    for symbol, quantity in holdings.items():
        value = STOCK_PRICES[symbol] * quantity
        print("{}: {} shares x ${:.2f} = ${:.2f}".format(symbol, quantity, STOCK_PRICES[symbol], value))
    print("Total investment: ${:.2f}".format(calculate_total(holdings)))


if __name__ == "__main__":
    main()
