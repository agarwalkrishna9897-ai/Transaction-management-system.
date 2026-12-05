# Transaction-management-system.
# Transaction Management System (Python OOP)

A menu-driven **Transaction Management System** built in Python using Object-Oriented Programming (OOP) concepts.

## Features

- **Create Account**: Register a new account with an account number, holder name, and initial balance.
- **Deposit Money**: Add funds to an existing account with input validation.
- **Withdraw Money**: Withdraw funds with insufficient-balance protection.
- **Transfer Money**: Transfer funds between two accounts while updating both transaction histories.
- **View Transaction History**: Display a numbered log of all deposits, withdrawals, and transfers for an account.
- **Check Balance**: Quickly view the current balance of any account.
- **Display All Accounts**: View all registered accounts in a formatted table.

## Project Structure

```text
transaction-management-system/
├── transaction_management_system.py   # Main OOP application & CLI menu
├── test_transaction_system.py         # Unit tests
├── README.md                          # Project documentation
└── .gitignore                         # Git ignore rules
```

## OOP Design

- `Account`: Encapsulates `account_number`, `name`, `balance`, and `transactions`, along with `deposit()`, `withdraw()`, `transfer()`, `show_transactions()`, and `display_details()`.
- `TransactionManagementSystem`: Manages the collection of `Account` objects and provides `find_account()`, `create_account()`, `deposit_money()`, `withdraw_money()`, `transfer_money()`, `transaction_history()`, `check_balance()`, and `display_all()`.

## Getting Started

### Prerequisites

- Python 3.10 or higher

### Run the Application

```bash
python transaction_management_system.py
```

### Run Tests

```bash
python -m unittest test_transaction_system.py -v
```
