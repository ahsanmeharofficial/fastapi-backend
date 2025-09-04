# ---------------------------------
# Encapsulation in Python (OOP)
#: Encapsulation ka matlab hai data aur methods ko ek class ke andar band karna.
#             Aur data ko direct access se protect karna (Private/Public variables).
# ---------------------------------

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder   # Public attribute
        self.__balance = balance               # Private attribute (double underscore)

    # Public method to show balance
    def get_balance(self):
        return f"{self.account_holder} ka balance hai: {self.__balance} PKR"

    # Public method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"{amount} PKR deposit hogya."
        else:
            return "Amount sahi daalo!"

    # Public method to withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return f"{amount} PKR withdraw hogya."
        else:
            return "Insufficient balance ya wrong amount!"

# ---------------------------------
# Usage
# ---------------------------------
account = BankAccount("Ali", 5000)

print(account.get_balance())    # Balance check
print(account.deposit(2000))    # Deposit money
print(account.get_balance())    
print(account.withdraw(3000))   # Withdraw money
print(account.get_balance())

# Encapsulation ke benefit:
# 1. Direct __balance ko change nahi kar sakte (protection)
# 2. Sirf methods ke through balance change hota hai
# 3. Data secure rehta hai, misuse nahi hota
