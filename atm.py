from bank_server import BankServer

class ATM:
    def __init__(self, atm_id: str, cash_inventory: int, bank_server: BankServer):
        self.atm_id = atm_id
        self.cash_inventory = cash_inventory
        self.bank_server = bank_server

    def withdraw_cash(self, card_number: str, entered_pin: str, amount: int) -> str:
        # Pre-condition: Is card already blocked?
        if self.bank_server.is_card_blocked(card_number):
            return "Transaction Rejected: Card is Blocked"

        # Validation Step: Authenticate PIN
        try:
            is_valid_pin = self.bank_server.authenticate(card_number, entered_pin)
        except ConnectionError:
            return "Error: Server Failure"

        if not is_valid_pin:
            # Check if it was blocked during this attempt
            if self.bank_server.is_card_blocked(card_number):
                return "Error: Card Blocked (Maximum attempts reached)"
            return "Error: Invalid PIN"

        # Validation Step: Amount checks
        if amount <= 0:
            return "Error: Invalid Amount"

        if amount % 100 != 0:
            return "Error: Invalid Denomination"

        # Validation Step: Balance check
        if self.bank_server.get_balance(card_number) < amount:
            return "Error: Insufficient Balance"

        # Validation Step: ATM Cash check
        if self.cash_inventory < amount:
            if self.cash_inventory == 0:
                return "Error: ATM Out of Cash"
            return "Error: ATM Insufficient Cash"

        # Success Path
        if self.bank_server.debit(card_number, amount):
            self.cash_inventory -= amount
            self._generate_receipt(card_number, amount)
            self._send_sms(card_number, amount)
            return "Success: Transaction Complete"

        return "Error: Internal Failure"

    def _generate_receipt(self, card_number: str, amount: int):
        print(f"[RECEIPT] Dispensed ${amount} to card ending in {card_number[-4:]}")

    def _send_sms(self, card_number: str, amount: int):
        print(f"[SMS] Notification: ${amount} withdrawn successfully.")
