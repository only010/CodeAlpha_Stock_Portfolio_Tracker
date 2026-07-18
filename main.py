import csv

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}


def show_available_stocks():
    print("\nAvailable Stocks and Prices:")
    print("-" * 35)
    for stock, price in STOCK_PRICES.items():
        print(f"{stock}: ${price}")
    print("-" * 35)


def get_portfolio():
    portfolio = {}

    while True:
        stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").strip().upper()

        if stock_name == "DONE":
            break

        if stock_name not in STOCK_PRICES:
            print("Stock not found in price list. Please choose from available stocks.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Please enter a valid integer quantity.")
            continue

        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity

        print(f"Added {quantity} shares of {stock_name}")

    return portfolio


def display_summary(portfolio):
    if not portfolio:
        print("\nNo stocks were added to the portfolio.")
        return 0

    print("\nPortfolio Summary")
    print("=" * 50)
    print(f"{'Stock':<10}{'Price':<10}{'Quantity':<10}{'Total Value':<15}")
    print("-" * 50)

    total_investment = 0

    for stock, quantity in portfolio.items():
        price = STOCK_PRICES[stock]
        total_value = price * quantity
        total_investment += total_value
        print(f"{stock:<10}${price:<9}{quantity:<10}${total_value:<15}")

    print("-" * 50)
    print(f"{'Total Investment Value:':<30} ${total_investment}")
    print("=" * 50)

    return total_investment


def save_to_txt(portfolio, total_investment, filename="portfolio_summary.txt"):
    with open(filename, "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("=" * 40 + "\n")
        file.write(f"{'Stock':<10}{'Price':<10}{'Quantity':<10}{'Total Value':<15}\n")

        for stock, quantity in portfolio.items():
            price = STOCK_PRICES[stock]
            total_value = price * quantity
            file.write(f"{stock:<10}${price:<9}{quantity:<10}${total_value:<15}\n")

        file.write("=" * 40 + "\n")
        file.write(f"Total Investment Value: ${total_investment}\n")

    print(f"Portfolio saved to {filename}")


def save_to_csv(portfolio, total_investment, filename="portfolio_summary.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Price", "Quantity", "Total Value"])

        for stock, quantity in portfolio.items():
            price = STOCK_PRICES[stock]
            total_value = price * quantity
            writer.writerow([stock, price, quantity, total_value])

        writer.writerow([])
        writer.writerow(["Total Investment Value", total_investment])

    print(f"Portfolio saved to {filename}")


def main():
    print("=" * 50)
    print("WELCOME TO STOCK PORTFOLIO TRACKER")
    print("=" * 50)

    show_available_stocks()
    portfolio = get_portfolio()
    total_investment = display_summary(portfolio)

    if portfolio:
        save_option = input("\nDo you want to save the portfolio? (yes/no): ").strip().lower()
        if save_option == "yes":
            file_type = input("Save as TXT or CSV? ").strip().lower()

            if file_type == "txt":
                save_to_txt(portfolio, total_investment)
            elif file_type == "csv":
                save_to_csv(portfolio, total_investment)
            else:
                print("Invalid file type selected. File not saved.")

    print("\nThank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
