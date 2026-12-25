import csv

# Read stock symbols from the downloaded dataset
stock_symbols = []

with open("constituents.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        stock_symbols.append(row["Symbol"].upper())

portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    symbol = input("\nEnter stock symbol: ").upper()

    if symbol not in stock_symbols:
        print("Invalid stock symbol. Try again.")
        continue

    buy_price = float(input("Enter buying price: "))
    quantity = int(input("Enter number of shares: "))
    current_price = float(input("Enter current price: "))

    invested = buy_price * quantity
    current_value = current_price * quantity
    gain_loss = current_value - invested

    percentage = (gain_loss / invested) * 100

    portfolio.append([
        symbol,
        buy_price,
        quantity,
        current_price,
        invested,
        current_value,
        gain_loss,
        percentage
    ])

    choice = input("Add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

# Display portfolio summary
print("\n===== PORTFOLIO SUMMARY =====")

total_invested = 0
total_value = 0

for stock in portfolio:
    print("\nStock:", stock[0])
    print("Invested Amount:", round(stock[4], 2))
    print("Current Value:", round(stock[5], 2))
    print("Gain/Loss:", round(stock[6], 2))
    print("Percentage:", round(stock[7], 2), "%")

    total_invested += stock[4]
    total_value += stock[5]

print("\nTotal Investment:", round(total_invested, 2))
print("Total Current Value:", round(total_value, 2))
print("Total Gain/Loss:", round(total_value - total_invested, 2))

# Save results into CSV file
with open("portfolio_summary.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Symbol", "Buy Price", "Quantity",
        "Current Price", "Invested",
        "Current Value", "Gain/Loss", "Percentage"
    ])

    writer.writerows(portfolio)

print("\nPortfolio saved successfully!")
