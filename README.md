# CodeAlpha - Stock Portfolio Tracker

## Project Description
This project is a simple Stock Portfolio Tracker developed in Python for the CodeAlpha Python Programming Internship. It allows users to enter stock names and quantities, calculates the total investment value, and optionally saves the result in a TXT or CSV file.

## Objective
The objective of this project is to understand how dictionaries, loops, arithmetic operations, and file handling work together in a real-life inspired Python program.

## How It Works
1. The program shows a list of predefined stock symbols and prices.
2. The user enters the stock symbol and quantity.
3. The program stores all entered stocks in a portfolio dictionary.
4. It calculates the total value for each stock and the complete investment amount.
5. The user can optionally save the summary in a TXT or CSV file.

## Concepts Used
- Python
- dictionaries
- loops
- conditional statements
- arithmetic operations
- file handling
- `csv` module
- user input and output

## How to Run the Project
1. Install Python on your computer.
2. Download or clone this project folder.
3. Open terminal in the project folder.
4. Run the following command:

```bash
python main.py
```

5. Enter stock symbols from the available list.
6. Enter quantity for each stock.
7. Type `done` when finished.
8. Choose whether to save the result.

## Sample Output
```text
==================================================
WELCOME TO STOCK PORTFOLIO TRACKER
==================================================

Available Stocks and Prices:
-----------------------------------
AAPL: $180
TSLA: $250
GOOGL: $140
MSFT: $330
AMZN: $145
-----------------------------------

Enter stock symbol (or type 'done' to finish): AAPL
Enter quantity for AAPL: 2
Added 2 shares of AAPL

Enter stock symbol (or type 'done' to finish): TSLA
Enter quantity for TSLA: 1
Added 1 shares of TSLA

Enter stock symbol (or type 'done' to finish): done
```

## Project Structure
```text
CodeAlpha_Stock_Portfolio_Tracker/
├── main.py
├── README.md
└── .gitignore
```

## Note
- Stock prices are hardcoded as required in the internship task.
- This is a basic tracker and does not fetch live market prices.
- You can improve it later by connecting it to a stock API.
- TXT and CSV saving are optional extra features.

## Internship Task
Task 2: Stock Portfolio Tracker
