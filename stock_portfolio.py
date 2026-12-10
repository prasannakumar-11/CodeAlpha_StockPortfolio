
# CodeAlpha - Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("================================")
print("   STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

while True:
    stock_name = input("\nEnter stock name (or done): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            continue

        portfolio[stock_name] = (
            portfolio.get(stock_name, 0) + quantity
        )

    except ValueError:
        print("Please enter a valid number!")

print("\n========== PORTFOLIO ==========")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(stock, "Quantity:", quantity)
    print("Investment Value:", investment)

print("\nTotal Investment:", total_investment)

print("\nThank you for using Stock Portfolio Tracker!")
