stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 140,
    "MSFT": 300
}

total_investment = 0

print("=== STOCK PORTFOLIO TRACKER ===")

while True:
    stock = input("Enter stock name (or type done): ").strip().upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        try:
            qty = int(input("Enter quantity: "))
            total_investment += stock_prices[stock] * qty
        except:
            print("Enter a valid number")
    else:
        print("Stock not found")

# IMPORTANT: This runs after loop ends
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-----------------------\n")
    file.write(f"Total Investment: {total_investment}\n")

print("\nSaved successfully! Check portfolio.txt in your folder.")