#!/usr/bin/env python3

class Checkbook:
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
            return
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
        elif amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        print("Current Balance: ${:.2f}".format(self.balance))


def get_amount(prompt):
    """Safely prompt the user for a valid floating-point number."""
    try:
        return float(input(prompt))
    except ValueError:
        print("Invalid input. Please enter a valid numeric amount.")
        return None


def main():
    cb = Checkbook()
    while True:
        try:
            action = input("What would you like to do? (deposit, withdraw, balance, exit): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if action == 'exit':
            break
        elif action == 'deposit':
            amount = get_amount("Enter the amount to deposit: $")
            if amount is not None:
                cb.deposit(amount)
        elif action == 'withdraw':
            amount = get_amount("Enter the amount to withdraw: $")
            if amount is not None:
                cb.withdraw(amount)
        elif action == 'balance':
            cb.get_balance()
        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()