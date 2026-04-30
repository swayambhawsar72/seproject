class Account:
    def __init__(self, account_number: str, balance: int):
        self.account_number = account_number
        self.balance = balance

    def debit(self, amount: int) -> bool:
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False
