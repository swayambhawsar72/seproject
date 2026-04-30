import random
from card import Card
from account import Account

class BankServer:
    def __init__(self):
        self.cards = {}
        self.accounts = {}

    def register(self, card: Card, account: Account):
        self.cards[card.card_number] = card
        self.accounts[card.card_number] = account

    def is_card_blocked(self, card_number: str) -> bool:
        card = self.cards.get(card_number)
        return card.is_blocked if card else False

    def authenticate(self, card_number: str, entered_pin: str) -> bool:
        # Simulate edge case: 1% chance of server timeout
        if random.random() < 0.01:
            raise ConnectionError("Server Timeout")
            
        card = self.cards.get(card_number)
        if not card:
            return False
        return card.validate_pin(entered_pin)

    def get_balance(self, card_number: str) -> int:
        account = self.accounts.get(card_number)
        return account.balance if account else 0

    def debit(self, card_number: str, amount: int) -> bool:
        account = self.accounts.get(card_number)
        if account:
            return account.debit(amount)
        return False
