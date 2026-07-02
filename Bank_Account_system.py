# Bank Account System

class BankAccount:

    def __init__(self, emp_id, acc_no, emp_name, balance=1000):
        self.emp_id = emp_id
        self.acc_no = acc_no
        self.name = emp_name
        self.balance = balance

    def check_balance(self):
        return f"Current Balance: ₹{self.balance}"

    def deposit_amount(self, amount):
        self.balance += amount
        return f"₹{amount} deposited successfully.\nNew Balance: ₹{self.balance}"

    def withdraw_amount(self, amount):
        if amount > self.balance:
            return "Insufficient balance!"
        else:
            self.balance -= amount
            return f"₹{amount} withdrawn successfully.\nRemaining Balance: ₹{self.balance}"


# Create Account
account1 = BankAccount("E101", "12345", "Jasleen", 5000)

# Menu
while True:
    print("\n===== Bank Account System =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(account1.check_balance())

    elif choice == 2:
        amt = float(input("Enter amount to deposit: ₹"))
        print(account1.deposit_amount(amt))

    elif choice == 3:
        amt = float(input("Enter amount to withdraw: ₹"))
        print(account1.withdraw_amount(amt))

    elif choice == 4:
        print("Thank you for using the Banking System!")
        break

    else:
        print("Invalid choice! Please try again.")
        