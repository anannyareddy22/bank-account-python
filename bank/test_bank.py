import pytest
from bank import BankAccount, SavingsAccount 

def test_initial_balance_is_zero():
    acc = BankAccount("Test")
    assert acc.get_balance() == 0

def test_deposit_adds_money():
    acc = BankAccount("Test")
    acc.deposit(500)
    assert acc.get_balance() == 500

def test_withdraw_removes_money():
    acc = BankAccount("Test")
    acc.deposit(1000)
    acc.withdraw(300)
    assert acc.get_balance() == 700

def test_overdraft_fails():
    acc = BankAccount("Test")
    acc.deposit(100)
    with pytest.raises(ValueError):
        acc.withdraw(500)

def test_negative_deposit_fails():
    acc = BankAccount("Test")
    with pytest.raises(ValueError):
        acc.deposit(-50)

def test_apply_interest_calculates_correctly():
    acc = SavingsAccount("Test", 0.05)   # SavingsAccount, not BankAccount
    acc.deposit(1000)
    acc.apply_interest()                  # no argument needed
    assert acc.get_balance() == 1050

def test_interest_on_zero_balance():
    acc = SavingsAccount("Test", 0.05)
    acc.apply_interest()
    assert acc.get_balance() == 0

def test_savings_can_withdraw():
    acc = SavingsAccount("Test", 0.05)
    acc.deposit(1000)
    acc.apply_interest()
    acc.withdraw(1050)
    assert acc.get_balance() == 0