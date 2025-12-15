from datetime import date

# -------------------------------
# Base Class: Transaction
# -------------------------------
class Transaction:
    def __init__(self, amount, category, date_str, description=""):
        self.amount = amount
        self.category = category
        self.date = date_str
        self.description = description

    def apply(self, account):
        raise NotImplementedError("Subclasses must implement this method")

    def get_type(self):
        return self.__class__.__name__

    def display_info(self):
        print(f"{self.date} | {self.get_type():8} | {self.category:10} | ₹{self.amount:.2f} | {self.description}")

# -------------------------------
# Derived Class: Income
# -------------------------------
class Income(Transaction):
    def apply(self, account):
        account.balance += self.amount
        account.transactions.append(self)

# -------------------------------
# Derived Class: Expense
# -------------------------------
class Expense(Transaction):
    def apply(self, account):
        account.balance -= self.amount
        account.transactions.append(self)

# -------------------------------
# Account Class
# -------------------------------
class Account:
    def __init__(self):
        self.balance = 0.0
        self.transactions = []

    def add_transaction(self, transaction):
        transaction.apply(self)

    def get_balance(self):
        return self.balance

    def show_all_transactions(self):
        print("\nDate       | Type     | Category   | Amount     | Description")
        print("--------------------------------------------------------------")
        for tx in self.transactions:
            tx.display_info()
        print("--------------------------------------------------------------")
        print(f"Current Balance: ₹{self.balance:.2f}\n")


# Example usage
acc = Account()

# Income
t1 = Income(15000, "Salary", "2025-10-01", "October Salary")

# Expenses
t2 = Expense(2500, "Rent", "2025-10-05", "Room Rent")
t3 = Expense(1200, "Food", "2025-10-07", "Lunch & Dinner")
t4 = Expense(800, "Travel", "2025-10-10", "Bus / Auto")
t5 = Expense(1500, "Shopping", "2025-10-12", "Groceries & Essentials")

acc.add_transaction(t1)
acc.add_transaction(t2)
acc.add_transaction(t3)
acc.add_transaction(t4)
acc.add_transaction(t5)

acc.show_all_transactions()
