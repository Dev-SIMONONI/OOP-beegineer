"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance.
2. Provide a method to deposit money.
3. Provide a method to withdraw money (only if sufficient balance).
4. Provide a method to check current balance.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""

class Bank:
     accounts= {8887788:{"name":"oliver", "balance":2500}}
     
     def deposit(self, account, amount):
          for acc in self.accounts:
               if acc == account:
                    print(f"Send {amount} to account {account} account holder {self.accounts[acc]['name']}")
                    self.accounts[acc]["balance"]+=amount
                    return f"Transaction Sucessfull \n Current balance:{self.accounts[account]['balance']}"


     def withdraw(self, account, amount):
          for acc in self.accounts:
               if acc == account:
                    if self.accounts[acc]["balance"] >= amount:
                         self.accounts[acc]["balance"]-=amount
                         return f"Withdraw {amount} from {account} sucessfull"
                    else:
                         return f"Insuffient account balance"
               else:
                    return f"{account} does not exist"

     def get_balance(self, account):
          for acc in self.accounts:
               if acc == account:
                    return f"Account Balance:{self.accounts[acc]['balance']}"
          
my_account = Bank()

print(my_account.get_balance(8887788))
