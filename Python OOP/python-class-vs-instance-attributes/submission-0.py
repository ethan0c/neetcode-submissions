class BankAccount: 
    # TODO: Add class and instance attributes at their appropriate places
    total_accounts = 0
    total_balance = 0
    
    def __init__(self, name: str, balance: int) -> None:
        self.name = name
        self.__balance = balance

        BankAccount.total_accounts += 1
        BankAccount.total_balance += balance
        pass
    
    def get_balance(self) -> None:
        return self.__balance
    
 


# TODO: Create two accounts
# TODO: Print the information using the mentioned format

acc1 = BankAccount("Alice", 1000)
acc2 = BankAccount("Bob", 2000)

print(f"{acc1.name}'s balance: ${acc1.get_balance()}")
print(f"{acc2.name}'s balance: ${acc2.get_balance()}")
print(f"Total Accounts: {BankAccount.total_accounts}")
print(f"Total Balance: ${BankAccount.total_balance}")




