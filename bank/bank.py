class BankAccount:

  def __init__(self, owner):
    self.owner = owner
    self.balance = 0
  
  def deposit(self, amount):
    if amount < 0:
      raise ValueError("Deposit should be positive!")
    self.balance += amount
  
  def withdraw(self, amount):
    if amount <= 0:
      raise ValueError("Withdraw should be positive!")
    if amount > self.balance:
      raise ValueError("Not enough balance!")
    self.balance -= amount
  
  def get_balance(self):
    return self.balance 

class SavingsAccount(BankAccount):

  def __init__(self, owner, interest_rate):
    super().__init__(owner) # since we need to get the owner info 
    self.interest_rate = interest_rate

  def apply_interest(self):
    interest = self.balance * self.interest_rate
    self.deposit(interest)



acc1 = BankAccount("Akhilesh")
acc1.deposit(1000)
acc1.withdraw(200)
print(acc1.get_balance())  # should print 800

savings = SavingsAccount("Akhilesh", 0.05)
savings.deposit(1000)
savings.apply_interest()
print(savings.get_balance())  # should print 1050.0