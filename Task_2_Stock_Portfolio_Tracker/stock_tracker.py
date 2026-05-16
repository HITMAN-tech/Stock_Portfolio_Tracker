STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 130,
}


def show_available_stocks():
    print("Available stocks and prices:")
    for stock, price in STOCK_PRICES.items():
        print(f"{stock}: ${price}")
    print()


def save_report(lines, total_value):
    with open("portfolio_report.txt", "w", encoding="utf-8") as file:
        file.write("Stock Portfolio Report\n")
        file.write("----------------------\n")
        for line in lines:
            file.write(line + "\n")
        file.write("----------------------\n")
        file.write(f"Total Investment Value: ${total_value}\n")


def portfolio_tracker():
    total_value = 0
    report_lines = []

    print("Welcome to Stock Portfolio Tracker!")
    show_available_stocks()
    print("Enter stock symbol and quantity.")
    print("Type 'done' when you finish.\n")

    while True:
        stock_name = input("Enter stock symbol: ").upper().strip()

        if stock_name == "DONE":
            break

        if stock_name not in STOCK_PRICES:
            print("Stock not found. Please choose from the available list.\n")
            continue

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        price = STOCK_PRICES[stock_name]
        value = price * quantity
        total_value += value

        line = f"{stock_name} - Quantity: {quantity}, Price: ${price}, Value: ${value}"
        report_lines.append(line)
        print("Added:", line, "\n")

    print("\nYour Portfolio:")
    for line in report_lines:
        print(line)

    print("Total Investment Value: $", total_value)

    save_choice = input("Do you want to save this report? (yes/no): ").lower().strip()
    if save_choice == "yes":
        save_report(report_lines, total_value)
        print("Report saved as portfolio_report.txt")


if __name__ == "__main__":
    portfolio_tracker()

