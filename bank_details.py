class BankAccount:
    def __init__(self, account_number, balance=0):
        
        self.__account_number = account_number
        self.__balance = balance

    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")

    
    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance! Withdrawal failed.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")

    
    def get_account_details(self):
        return f"Account Number: {self.__account_number}, Balance: {self.__balance}"



account1 = BankAccount("123456", 5000)

print(account1.get_account_details())

account1.deposit(2000)
print(account1.get_account_details())

account1.withdraw(3000)
print(account1.get_account_details())

account1.withdraw(6000)  
print(account1.get_account_details())
