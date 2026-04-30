from card import Card
from account import Account
from bank_server import BankServer
from atm import ATM

def main():
    print("--- ATM Cash Withdrawal SUT (System Under Test) ---")
    
    server = BankServer()
    card = Card("1234567890123456", "1234")
    account = Account("ACC-1234", 1000)
    server.register(card, account)
    
    atm = ATM("ATM-01", 5000, server)

    print("\n[Test] Valid Withdrawal of 500")
    print("Result:", atm.withdraw_cash("1234567890123456", "1234", 500))

    print("\n[Test] Invalid Denomination (150)")
    print("Result:", atm.withdraw_cash("1234567890123456", "1234", 150))

    print("\n[Test] Invalid PIN (Attempt 1)")
    print("Result:", atm.withdraw_cash("1234567890123456", "9999", 100))

if __name__ == "__main__":
    main()
