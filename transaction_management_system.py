"""
Transaction Management System
A menu-driven Object-Oriented Programming (OOP) Python project.
"""


class Account:
    """Represents a bank account with balance and transaction history."""

    def __init__(self, account_number: int, name: str, balance: float = 0.0) -> None:
        self.account_number = account_number
        self.name = name
        self.balance = balance
        self.transactions: list[str] = []

    def deposit(self, amount: float) -> bool:
        """Deposit a positive amount into the account."""
        if amount <= 0:
            print("Invalid amount. Deposit amount must be greater than 0.")
            return False
        self.balance += amount
        self.transactions.append(f"Deposited Rs. {amount:.2f}")
        print(f"Amount Rs. {amount:.2f} deposited successfully.")
        return True

    def withdraw(self, amount: float) -> bool:
        """Withdraw an amount if sufficient balance is available."""
        if amount <= 0:
            print("Invalid amount. Withdrawal amount must be greater than 0.")
            return False
        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdrew Rs. {amount:.2f}")
            print(f"Amount Rs. {amount:.2f} withdrawn successfully.")
            return True
        print("Insufficient balance.")
        return False

    def transfer(self, receiver: "Account", amount: float) -> bool:
        """Transfer an amount from this account to the receiver's account."""
        if amount <= 0:
            print("Invalid amount. Transfer amount must be greater than 0.")
            return False
        if self.account_number == receiver.account_number:
            print("Sender and receiver accounts cannot be the same.")
            return False
        if amount <= self.balance:
            self.balance -= amount
            receiver.balance += amount
            self.transactions.append(
                f"Transferred Rs. {amount:.2f} to Account {receiver.account_number}"
            )
            receiver.transactions.append(
                f"Received Rs. {amount:.2f} from Account {self.account_number}"
            )
            print("Transfer successful.")
            return True
        print("Insufficient balance.")
        return False

    def show_transactions(self) -> None:
        """Display the transaction history for this account."""
        print(f"\n--- Transaction History for Account {self.account_number} ({self.name}) ---")
        if self.transactions:
            for idx, transaction in enumerate(self.transactions, start=1):
                print(f"{idx}. {transaction}")
        else:
            print("No transactions found.")

    def display_details(self) -> None:
        """Display account number, holder name, and current balance."""
        print(f"{self.account_number:<15} {self.name:<25} Rs. {self.balance:.2f}")


class TransactionManagementSystem:
    """Manages multiple accounts and menu-driven banking operations."""

    def __init__(self) -> None:
        self.accounts: list[Account] = []

    def find_account(self, account_number: int) -> Account | None:
        """Find and return an Account by its account number, or None if not found."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    def create_account(self) -> None:
        """Prompt user input and create a new bank account."""
        try:
            account_number = int(input("Enter Account Number: "))
        except ValueError:
            print("Invalid account number. Please enter digits only.")
            return

        if self.find_account(account_number) is not None:
            print("An account with this number already exists.")
            return

        name = input("Enter Account Holder Name: ").strip()
        if not name:
            print("Account holder name cannot be empty.")
            return

        try:
            balance = float(input("Enter Initial Balance: "))
        except ValueError:
            print("Invalid balance. Please enter a numeric value.")
            return

        if balance < 0:
            print("Initial balance cannot be negative.")
            return

        account = Account(account_number, name, balance)
        self.accounts.append(account)
        print("Account created successfully.")

    def deposit_money(self) -> None:
        """Deposit money into an existing account."""
        try:
            account_number = int(input("Enter Account Number: "))
        except ValueError:
            print("Invalid account number.")
            return

        account = self.find_account(account_number)
        if account:
            try:
                amount = float(input("Enter Amount to Deposit: "))
            except ValueError:
                print("Invalid amount.")
                return
            account.deposit(amount)
        else:
            print("Account not found.")

    def withdraw_money(self) -> None:
        """Withdraw money from an existing account."""
        try:
            account_number = int(input("Enter Account Number: "))
        except ValueError:
            print("Invalid account number.")
            return

        account = self.find_account(account_number)
        if account:
            try:
                amount = float(input("Enter Amount to Withdraw: "))
            except ValueError:
                print("Invalid amount.")
                return
            account.withdraw(amount)
        else:
            print("Account not found.")

    def transfer_money(self) -> None:
        """Transfer money between two existing accounts."""
        try:
            sender_number = int(input("Enter Sender Account Number: "))
            receiver_number = int(input("Enter Receiver Account Number: "))
        except ValueError:
            print("Invalid account number.")
            return

        sender = self.find_account(sender_number)
        receiver = self.find_account(receiver_number)

        if sender and receiver:
            try:
                amount = float(input("Enter Amount to Transfer: "))
            except ValueError:
                print("Invalid amount.")
                return
            sender.transfer(receiver, amount)
        else:
            print("Invalid sender or receiver account number.")

    def transaction_history(self) -> None:
        """Show transaction history for a specific account."""
        try:
            account_number = int(input("Enter Account Number: "))
        except ValueError:
            print("Invalid account number.")
            return

        account = self.find_account(account_number)
        if account:
            account.show_transactions()
        else:
            print("Account not found.")

    def check_balance(self) -> None:
        """Display the current balance of a specific account."""
        try:
            account_number = int(input("Enter Account Number: "))
        except ValueError:
            print("Invalid account number.")
            return

        account = self.find_account(account_number)
        if account:
            print(f"Current Balance for {account.name} ({account.account_number}): Rs. {account.balance:.2f}")
        else:
            print("Account not found.")

    def display_all(self) -> None:
        """Display all registered accounts."""
        if not self.accounts:
            print("No accounts found.")
            return

        print("\n--- All Accounts ---")
        print(f"{'Account No':<15} {'Name':<25} {'Balance'}")
        print("-" * 55)
        for account in self.accounts:
            account.display_details()


def main() -> None:
    system = TransactionManagementSystem()

    while True:
        print("\n=== Transaction Management System ===")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. View Transaction History")
        print("6. Check Balance")
        print("7. Display All Accounts")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            system.create_account()
        elif choice == "2":
            system.deposit_money()
        elif choice == "3":
            system.withdraw_money()
        elif choice == "4":
            system.transfer_money()
        elif choice == "5":
            system.transaction_history()
        elif choice == "6":
            system.check_balance()
        elif choice == "7":
            system.display_all()
        elif choice == "8":
            print("System closed. Thank you for using Transaction Management System.")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 8.")


if __name__ == "__main__":
    main()
