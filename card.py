class Card:
    def __init__(self, card_number: str, pin: str):
        self.card_number = card_number
        self.pin = pin
        self.is_blocked = False
        self.failed_attempts = 0

    def validate_pin(self, entered_pin: str) -> bool:
        if self.is_blocked:
            return False
            
        if self.pin == entered_pin:
            self.failed_attempts = 0
            return True
        else:
            self.failed_attempts += 1
            if self.failed_attempts >= 3:
                self.is_blocked = True
            return False
