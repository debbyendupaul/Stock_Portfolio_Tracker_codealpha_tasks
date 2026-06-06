import csv
import os
from datetime import datetime
 
# Hardcoded stock prices (USD)
STOCK_PRICES = {
    "AAPL":  182.50,
    "TSLA":  248.75,
    "GOOGL": 175.30,
    "MSFT":  415.20,
    "AMZN":  195.60,
    "NVDA":  875.40,
    "META":  505.10,
    "NFLX":  635.80,
}
 
DIVIDER = "-" * 52
 
 
def show_available_stocks():
    print("\nAvailable Stocks:")
    print(DIVIDER)
    print(f"  {'Symbol':<8} {'Price (USD)':>12}")
    print(DIVIDER)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<8} ${price:>11.2f}")
    print(DIVIDER)
 
 
def get_portfolio():
    portfolio = {}
 
    print("\nEnter stock symbol and quantity (type 'done' to finish).")
    print("Example: AAPL 10\n")
 
    while True:
        entry = input("  Stock & Qty: ").strip().upper()
 
        if entry == "DONE":
            if not portfolio:
                print("! You haven't added any stocks yet.")
                continue
            break
 
        parts = entry.split()
 
        if len(parts) != 2:
            print("! Format: SYMBOL QUANTITY  (e.g. TSLA 5)")
            continue
 
        symbol, qty_str = parts
 
        if symbol not in STOCK_PRICES:
            print(f"! '{symbol}' not found. Choose from: {', '.join(STOCK_PRICES)}")
            continue
 
        try:
            qty = int(qty_str)
            if qty <= 0:
                print("! Quantity must be a positive whole number.")
                continue
        except ValueError:
            print("! Quantity must be a whole number.")
            continue
 
        if symbol in portfolio:
            portfolio[symbol] += qty
            print(f"  Updated {symbol}: total {portfolio[symbol]} shares.")
        else:
            portfolio[symbol] = qty
            print(f"  Added {symbol} x{qty}.")
 
    return portfolio
 
 
def display_summary(portfolio):
    print("\n" + "=" * 52)
    print("          STOCK PORTFOLIO SUMMARY")
    print("=" * 52)
    print(f"  {'Symbol':<8} {'Qty':>5}  {'Price':>10}  {'Value':>12}")
    print(DIVIDER)
 
    total = 0.0
    rows = []
 
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * qty
        total += value
        print(f"  {symbol:<8} {qty:>5}  ${price:>9.2f}  ${value:>11.2f}")
        rows.append((symbol, qty, price, value))
 
    print(DIVIDER)
    print(f"  {'TOTAL INVESTMENT':>28}  ${total:>11.2f}")
    print("=" * 52)
 
    return rows, total
 
 
def save_results(rows, total):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename_ts = datetime.now().strftime("%Y%m%d_%H%M%S")
 
    choice = input("\nSave results? (1) TXT  (2) CSV  (3) Both  (4) Skip: ").strip()
 
    if choice in ("1", "3"):
        txt_file = f"portfolio_{filename_ts}.txt"
        with open(txt_file, "w") as f:
            f.write("STOCK PORTFOLIO SUMMARY\n")
            f.write(f"Generated: {timestamp}\n")
            f.write("=" * 52 + "\n")
            f.write(f"  {'Symbol':<8} {'Qty':>5}  {'Price':>10}  {'Value':>12}\n")
            f.write("-" * 52 + "\n")
            for symbol, qty, price, value in rows:
                f.write(f"  {symbol:<8} {qty:>5}  ${price:>9.2f}  ${value:>11.2f}\n")
            f.write("-" * 52 + "\n")
            f.write(f"  {'TOTAL INVESTMENT':>28}  ${total:>11.2f}\n")
            f.write("=" * 52 + "\n")
        print(f"  ✓ Saved as '{txt_file}'")
 
    if choice in ("2", "3"):
        csv_file = f"portfolio_{filename_ts}.csv"
        with open(csv_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Generated", timestamp])
            writer.writerow([])
            writer.writerow(["Symbol", "Quantity", "Price (USD)", "Value (USD)"])
            for symbol, qty, price, value in rows:
                writer.writerow([symbol, qty, f"{price:.2f}", f"{value:.2f}"])
            writer.writerow([])
            writer.writerow(["", "", "Total Investment", f"{total:.2f}"])
        print(f"  ✓ Saved as '{csv_file}'")
 
    if choice == "4":
        print("  Results not saved.")
 
    if choice not in ("1", "2", "3", "4"):
        print("  ! Invalid choice. Results not saved.")
 
 
def main():
    print("=" * 52)
    print("       SIMPLE STOCK PORTFOLIO TRACKER")
    print("=" * 52)
 
    show_available_stocks()
    portfolio = get_portfolio()
    rows, total = display_summary(portfolio)
    save_results(rows, total)
 
    print("\nThank you for using Stock Portfolio Tracker!\n")
 
 
if __name__ == "__main__":
    main()
