import random

class Account:
    charges = 10
    bank_balance = 100000
    interest_rate = 0.05
    amount_expected_pay1 = 60000
    amount_expected_pay2 = 40000

    def __init__(self, name, balance, type):
        self.name = name
        self.balance = balance
        self.type = type
        self.acc_number = random.randint(1000000000, 9999999999)

    def deposit(self, amount):
        if amount < 0:
            return "Invalid amount, transaction not successful."
        else:
            self.balance += amount
            return "Transaction successful."

    def add_bonus(self):
        if 10000 < self.balance <= 20000:
            self.balance += 2000
            return f"Bonus added successfully. New balance is {self.balance:,}"
        elif 20000 < self.balance <= 50000:
            self.balance += 3000
            return f"Bonus added successfully. New balance is {self.balance:,}"
        elif self.balance > 50000:
            self.balance += 5000
            return f"Bonus added successfully. New balance is {self.balance:,}"
        else:
            return "You have not reached the bonus limit. Please deposit more cash."

    def checked_balance(self):
        return f"The balance is: {self.balance:,}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid withdrawal amount."
        elif amount + self.charges > self.balance:
            return "Insufficient balance."
        else:
            self.balance -= (amount + self.charges)
            return f"Withdrawal successful. New balance: {self.balance:,}"

    def transfer(self, target_account, amount):
        if amount > self.balance:
            return "Insufficient balance."
        else:
            self.withdraw(amount)
            target_account.deposit(amount)
            return f"Transferred {amount:,} from {self.name} to {target_account.name}"

    def Borrow_money(self, target_account, amount):
        if amount > self.bank_balance:
            return "Insufficient bank balance."
        else:
            self.bank_balance -= amount
            target_account.deposit(amount)
            return f"Borrowed {amount:,} to {target_account.name}. Remaining bank balance: {self.bank_balance:,}"

    def paying_loan(self, target_account, amount):
        if amount <= 0:
            return "Invalid amount."
        
        # Choose expected payment based on target
        expected_amount = self.amount_expected_pay1 if target_account == self else self.amount_expected_pay2
        interest = expected_amount * self.interest_rate
        total_due = expected_amount + interest
        
        if amount < total_due:
            remaining = total_due - amount
            self.withdraw(amount)
            self.bank_balance += amount
            return f"Partial payment made. Remaining loan balance: {remaining:,}"
        else:
            self.withdraw(total_due)
            self.bank_balance += total_due
            return f"Loan fully paid. Thank you!"

# Create accounts
justice = Account("yusuf", 50000, "savings")
morgak = Account("morgak", 20000, "current")
joe = Account("joe", 6000, "savings")

print(justice.Borrow_money(justice, 40000))
print(justice.add_bonus())
print(justice.checked_balance())

print(morgak.Borrow_money(morgak, 50000))
print(morgak.checked_balance())
print(morgak.add_bonus())

print(justice.paying_loan(justice, 60000))
