# Stock_Portfolio_Tracker.py
# ✅ Simple Stock Portfolio Tracker
# Author: Sanika
# Features:
# - Input stock name and quantity
# - Hardcoded stock prices using dictionary
# - Calculate total investment
# - Save portfolio summary to a file

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "MSFT": 330
}

# Initialize total investment and portfolio dictionary
total_investment = 0
portfolio = {}

print("📈 Welcome to Stock Portfolio Tracker")
print("Available stocks: ", ", ".join(stock_prices.keys()))

while True:
    stock_name = input("Enter stock name (or type 'done' to finish): ").upper()
    
    if stock_name == "DONE":
        break
    
    if stock_name in stock_prices:
        while True:
            try:
                quantity = int(input(f"Enter quantity for {stock_name}: "))
                if quantity < 0:
                    print("❌ Quantity cannot be negative. Try again.")
                    continue
                break
            except ValueError:
                print("❌ Please enter a valid number.")
        
        portfolio[stock_name] = quantity
        total_investment += stock_prices[stock_name] * quantity
        
    else:
        print("❌ Stock not found in price list. Try again.")

# Display portfolio summary
print("\n📊 Your Portfolio Summary:")
for stock, qty in portfolio.items():
    print(f"{stock} - {qty} shares - Price per share: ${stock_prices[stock]}")

print(f"\n💰 Total Investment Value: ${total_investment}")

# Optional: Save to file
save = input("Do you want to save this to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("------------------------\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock} - {qty} shares - Price per share: ${stock_prices[stock]}\n")
        file.write(f"\nTotal Investment: ${total_investment}\n")
    
    print("✅ Portfolio saved to portfolio.txt")

print("🎉 Thank you for using Stock Portfolio Tracker!")