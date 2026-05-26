# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 320
}

# Variable to store total investment
total_investment = 0

# Dictionary to store portfolio
portfolio = {}

print("Welcome to Stock Portfolio Tracker")

# Number of stocks
n = int(input("Enter number of stocks: "))

# Input stock details
for i in range(n):

    stock_name = input("Enter stock symbol: ").upper()

    # Check if stock exists
    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        # Store in portfolio
        portfolio[stock_name] = quantity

    else:
        print("Stock not available.")

# Display portfolio summary
print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    value = price * quantity

    total_investment += value

    print(f"{stock} : {quantity} shares × ${price} = ${value}")

# Display total investment
print(f"\nTotal Investment Value = ${total_investment}")

# Optional: Save to a text file
with open("portfolio.txt", "w") as file:

    file.write("Portfolio Summary\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        value = price * quantity

        file.write(f"{stock} : {quantity} shares × ${price} = ${value}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio saved to portfolio.txt")