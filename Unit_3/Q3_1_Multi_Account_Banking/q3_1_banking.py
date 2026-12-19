"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 3
Question Number: 3.1
Title: Multi-Account Banking Application
"""


class BankAccount:
    """
    A bank account with encapsulation.

    - __balance        : private attribute (name-mangled, not directly accessible)
    - _account_number  : protected attribute (single underscore convention)
    - transactions     : list storing the transaction history
    Class variables (shared by all accounts):
    - total_accounts   : how many accounts have been created
    - interest_rate    : bank interest rate in percent
    """

    total_accounts = 0
    interest_rate = 4.0  # percent per year

    def __init__(self, account_number, holder_name, opening_balance=0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError(
                "Invalid account number. It must be exactly 10 digits."
            )
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        self._account_number = str(account_number)
        self.holder_name = holder_name
        self.__balance = float(opening_balance)
        self.transactions = []

        BankAccount.total_accounts += 1
        self.transactions.append(
            f"Account opened with Rs. {self.__balance:,.2f}"
        )

    # ---------- static method: belongs to class, no self/cls ----------
    @staticmethod
    def validate_account_number(account_number):
        """Return True if account number is exactly 10 digits."""
        account_number = str(account_number).strip()
        return len(account_number) == 10 and account_number.isdigit()

    # ---------- class method: works on class variables ----------
    @classmethod
    def update_interest_rate(cls, new_rate):
        """Update the bank interest rate for all accounts."""
        if new_rate < 0:
            print("Interest rate cannot be negative.")
            return False
        cls.interest_rate = float(new_rate)
        print(f"Bank interest rate updated to {cls.interest_rate:.2f}%")
        return True

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    # ---------- getters (safe access to private/protected data) ----------
    def get_account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ---------- core operations ----------
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return False
        self.__balance += amount
        self.transactions.append(
            f"Deposited Rs. {amount:,.2f} | Balance: Rs. {self.__balance:,.2f}"
        )
        print(
            f"Deposited Rs. {amount:,.2f} in {self._account_number}. "
            f"New balance: Rs. {self.__balance:,.2f}"
        )
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return False
        # Overdraft protection: cannot withdraw more than balance
        if amount > self.__balance:
            print(
                f"Withdrawal failed (overdraft protection): "
                f"Rs. {amount:,.2f} is more than balance "
                f"Rs. {self.__balance:,.2f} in {self._account_number}."
            )
            self.transactions.append(
                f"FAILED withdrawal of Rs. {amount:,.2f} (insufficient balance)"
            )
            return False
        self.__balance -= amount
        self.transactions.append(
            f"Withdrew Rs. {amount:,.2f} | Balance: Rs. {self.__balance:,.2f}"
        )
        print(
            f"Withdrew Rs. {amount:,.2f} from {self._account_number}. "
            f"New balance: Rs. {self.__balance:,.2f}"
        )
        return True

    def transfer(self, other_account, amount):
        """Transfer money from this account to another BankAccount object."""
        if amount <= 0:
            print("Transfer amount must be greater than zero.")
            return False
        if other_account is self:
            print("Cannot transfer to the same account.")
            return False
        if amount > self.__balance:
            print(
                f"Transfer failed: Rs. {amount:,.2f} is more than balance "
                f"Rs. {self.__balance:,.2f} in {self._account_number}."
            )
            self.transactions.append(
                f"FAILED transfer of Rs. {amount:,.2f} to "
                f"{other_account.get_account_number()} (insufficient balance)"
            )
            return False

        self.__balance -= amount
        other_account.__balance += amount

        self.transactions.append(
            f"Transferred Rs. {amount:,.2f} to "
            f"{other_account.get_account_number()} ({other_account.holder_name}) "
            f"| Balance: Rs. {self.__balance:,.2f}"
        )
        other_account.transactions.append(
            f"Received Rs. {amount:,.2f} from "
            f"{self._account_number} ({self.holder_name}) "
            f"| Balance: Rs. {other_account.__balance:,.2f}"
        )
        print(
            f"Transferred Rs. {amount:,.2f} from {self._account_number} "
            f"({self.holder_name}) to {other_account.get_account_number()} "
            f"({other_account.holder_name})."
        )
        print(f"  Sender balance  : Rs. {self.__balance:,.2f}")
        print(f"  Receiver balance: Rs. {other_account.__balance:,.2f}")
        return True

    def apply_interest(self):
        """Add one year of interest using the class interest rate."""
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.transactions.append(
            f"Interest credited Rs. {interest:,.2f} "
            f"at {BankAccount.interest_rate:.2f}% "
            f"| Balance: Rs. {self.__balance:,.2f}"
        )
        print(
            f"Interest Rs. {interest:,.2f} credited to "
            f"{self._account_number}. New balance: Rs. {self.__balance:,.2f}"
        )
        return interest

    def show_history(self):
        print(f"\nTransaction history for {self._account_number} "
              f"({self.holder_name}):")
        for i, entry in enumerate(self.transactions, start=1):
            print(f"  {i}. {entry}")

    def display(self):
        print(
            f"Account: {self._account_number} | Holder: {self.holder_name} | "
            f"Balance: Rs. {self.__balance:,.2f}"
        )


def find_account(accounts, account_number):
    """Return the account object with this number, or None."""
    for account in accounts:
        if account.get_account_number() == str(account_number).strip():
            return account
    return None


def run_demo():
    """Deterministic sample run through all features."""
    print("=" * 60)
    print("Q3.1 Multi-Account Banking Application - Demo")
    print("=" * 60)

    # 1. Validate account numbers using @staticmethod
    print("\n--- Validating account numbers (@staticmethod) ---")
    for number in ["1002003001", "12345", "100200300A", "1002003002"]:
        valid = BankAccount.validate_account_number(number)
        print(f"{number}: {'Valid' if valid else 'Invalid'}")

    # 2. Create multiple accounts
    print("\n--- Creating accounts ---")
    aditya = BankAccount("1002003001", "Aditya", 50000)
    aditya.display()
    priya = BankAccount("1002003002", "Priya", 30000)
    priya.display()
    rahul = BankAccount("1002003003", "Rahul", 10000)
    rahul.display()
    accounts = [aditya, priya, rahul]
    print(f"Total accounts created: {BankAccount.get_total_accounts()}")
    print(f"Current interest rate: {BankAccount.interest_rate:.2f}%")

    # 3. Deposit
    print("\n--- Deposit ---")
    aditya.deposit(15000)
    priya.deposit(5000)

    # 4. Withdraw (successful) and failed overdraft attempt
    print("\n--- Withdraw ---")
    rahul.withdraw(4000)
    print("Trying to withdraw more than balance (overdraft protection):")
    rahul.withdraw(20000)

    # 5. Transfer between two account objects
    print("\n--- Transfer between accounts ---")
    aditya.transfer(priya, 10000)
    print("Trying a transfer larger than the sender's balance:")
    rahul.transfer(aditya, 50000)

    # 6. Update interest rate using @classmethod, then apply interest
    print("\n--- Updating interest rate (@classmethod) ---")
    BankAccount.update_interest_rate(5.5)
    print(f"Interest rate seen by all accounts: "
          f"{BankAccount.interest_rate:.2f}%")
    for account in accounts:
        account.apply_interest()

    # 7. Final balances and transaction histories
    print("\n--- Final balances ---")
    for account in accounts:
        account.display()

    print("\n--- Transaction histories ---")
    for account in accounts:
        account.show_history()

    print(f"\nTotal accounts in bank: {BankAccount.get_total_accounts()}")
    print("Demo finished.")


def read_amount(prompt):
    """Read a positive amount from the user, return None if invalid."""
    try:
        amount = float(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return None
    if amount <= 0:
        print("Amount must be greater than zero.")
        return None
    return amount


def run_menu():
    """Interactive CLI menu to manage multiple accounts."""
    accounts = []

    print("=" * 60)
    print("Multi-Account Banking Application")
    print("=" * 60)

    while True:
        print("\n--- Bank Menu ---")
        print("1. Create account")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Transfer money")
        print("5. Check balance")
        print("6. View transaction history")
        print("7. View all accounts")
        print("8. Update interest rate")
        print("9. Apply interest to an account")
        print("10. Validate an account number")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            number = input("Enter 10-digit account number: ").strip()
            if not BankAccount.validate_account_number(number):
                print("Invalid account number. It must be exactly 10 digits.")
                continue
            if find_account(accounts, number) is not None:
                print("An account with this number already exists.")
                continue
            name = input("Enter account holder name: ").strip()
            try:
                opening = float(input("Enter opening balance: "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            try:
                account = BankAccount(number, name, opening)
            except ValueError as error:
                print(error)
                continue
            accounts.append(account)
            print("Account created successfully.")
            account.display()
            print(f"Total accounts: {BankAccount.get_total_accounts()}")

        elif choice in ("2", "3", "5", "6", "9"):
            number = input("Enter account number: ").strip()
            account = find_account(accounts, number)
            if account is None:
                print("Account not found.")
                continue
            if choice == "2":
                amount = read_amount("Enter deposit amount: ")
                if amount is not None:
                    account.deposit(amount)
            elif choice == "3":
                amount = read_amount("Enter withdrawal amount: ")
                if amount is not None:
                    account.withdraw(amount)
            elif choice == "5":
                account.display()
            elif choice == "6":
                account.show_history()
            elif choice == "9":
                account.apply_interest()

        elif choice == "4":
            sender_number = input("Enter sender account number: ").strip()
            receiver_number = input("Enter receiver account number: ").strip()
            sender = find_account(accounts, sender_number)
            receiver = find_account(accounts, receiver_number)
            if sender is None or receiver is None:
                print("Sender or receiver account not found.")
                continue
            amount = read_amount("Enter transfer amount: ")
            if amount is not None:
                sender.transfer(receiver, amount)

        elif choice == "7":
            if not accounts:
                print("No accounts yet.")
            else:
                for account in accounts:
                    account.display()
                print(f"Total accounts: {BankAccount.get_total_accounts()}")
                print(f"Interest rate: {BankAccount.interest_rate:.2f}%")

        elif choice == "8":
            try:
                rate = float(input("Enter new interest rate (%): "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            BankAccount.update_interest_rate(rate)

        elif choice == "10":
            number = input("Enter account number to validate: ").strip()
            if BankAccount.validate_account_number(number):
                print(f"{number} is a valid account number.")
            else:
                print(f"{number} is NOT a valid account number "
                      f"(must be exactly 10 digits).")

        elif choice == "0":
            print("Thank you for using the Banking Application. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from the menu.")


if __name__ == "__main__":
    import sys

    if "--demo" in sys.argv:
        run_demo()
    else:
        run_menu()
