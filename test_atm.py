import unittest
from unittest.mock import patch
from card import Card
from account import Account
from bank_server import BankServer
from atm import ATM

class TestWhiteBox(unittest.TestCase):
    def setUp(self):
        self.server = BankServer()
        self.card = Card("1111222233334444", "1234")
        self.account = Account("ACC-001", 1000)
        self.server.register(self.card, self.account)
        self.atm = ATM("ATM-01", 5000, self.server)
        self.card_num = "1111222233334444"

    @patch('bank_server.random.random')
    def test_wb01_success_path(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "1234", 500)
        self.assertEqual(res, "Success: Transaction Complete")

    @patch('bank_server.random.random')
    def test_wb02_invalid_pin_1st(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "9999", 500)
        self.assertEqual(res, "Error: Invalid PIN")

    @patch('bank_server.random.random')
    def test_wb03_invalid_pin_2nd(self, mock_random):
        mock_random.return_value = 0.5
        self.atm.withdraw_cash(self.card_num, "9999", 500) # 1st
        res = self.atm.withdraw_cash(self.card_num, "9999", 500) # 2nd
        self.assertEqual(res, "Error: Invalid PIN")

    @patch('bank_server.random.random')
    def test_wb04_invalid_pin_3rd(self, mock_random):
        mock_random.return_value = 0.5
        self.atm.withdraw_cash(self.card_num, "9999", 500) # 1st
        self.atm.withdraw_cash(self.card_num, "9999", 500) # 2nd
        res = self.atm.withdraw_cash(self.card_num, "9999", 500) # 3rd
        self.assertEqual(res, "Error: Card Blocked (Maximum attempts reached)")

    @patch('bank_server.random.random')
    def test_wb05_blocked_card_access(self, mock_random):
        mock_random.return_value = 0.5
        self.card.is_blocked = True
        res = self.atm.withdraw_cash(self.card_num, "1234", 500)
        self.assertEqual(res, "Transaction Rejected: Card is Blocked")

    @patch('bank_server.random.random')
    def test_wb06_amount_zero(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "1234", 0)
        self.assertEqual(res, "Error: Invalid Amount")

    @patch('bank_server.random.random')
    def test_wb07_negative_amount(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "1234", -100)
        self.assertEqual(res, "Error: Invalid Amount")

    @patch('bank_server.random.random')
    def test_wb08_valid_amount(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "1234", 100)
        self.assertEqual(res, "Success: Transaction Complete")

    @patch('bank_server.random.random')
    def test_wb09_invalid_denomination(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "1234", 150)
        self.assertEqual(res, "Error: Invalid Denomination")

    @patch('bank_server.random.random')
    def test_wb10_valid_denomination(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "1234", 200)
        self.assertEqual(res, "Success: Transaction Complete")

    @patch('bank_server.random.random')
    def test_wb11_insufficient_balance(self, mock_random):
        mock_random.return_value = 0.5
        self.account.balance = 400
        res = self.atm.withdraw_cash(self.card_num, "1234", 500)
        self.assertEqual(res, "Error: Insufficient Balance")

    @patch('bank_server.random.random')
    def test_wb12_sufficient_balance(self, mock_random):
        mock_random.return_value = 0.5
        self.account.balance = 500
        res = self.atm.withdraw_cash(self.card_num, "1234", 500)
        self.assertEqual(res, "Success: Transaction Complete")

    @patch('bank_server.random.random')
    def test_wb13_atm_no_cash(self, mock_random):
        mock_random.return_value = 0.5
        self.atm.cash_inventory = 0
        res = self.atm.withdraw_cash(self.card_num, "1234", 500)
        self.assertEqual(res, "Error: ATM Out of Cash")

    @patch('bank_server.random.random')
    def test_wb14_atm_insufficient_cash(self, mock_random):
        mock_random.return_value = 0.5
        self.atm.cash_inventory = 400
        res = self.atm.withdraw_cash(self.card_num, "1234", 500)
        self.assertEqual(res, "Error: ATM Insufficient Cash")

    @patch('bank_server.random.random')
    def test_wb15_server_timeout(self, mock_random):
        mock_random.return_value = 0.001 # Force timeout
        res = self.atm.withdraw_cash(self.card_num, "1234", 500)
        self.assertEqual(res, "Error: Server Failure")


class TestBlackBox(unittest.TestCase):
    def setUp(self):
        self.server = BankServer()
        self.card = Card("5555666677778888", "4321")
        self.account = Account("ACC-002", 1000)
        self.server.register(self.card, self.account)
        self.atm = ATM("ATM-02", 5000, self.server)
        self.card_num = "5555666677778888"
        self.pin = "4321"

    @patch('bank_server.random.random')
    def test_bb01_valid(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 500)
        self.assertEqual(res, "Success: Transaction Complete")

    @patch('bank_server.random.random')
    def test_bb02_invalid_pin(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, "0000", 100)
        self.assertEqual(res, "Error: Invalid PIN")

    @patch('bank_server.random.random')
    def test_bb03_pin_blocked_after_3_attempts(self, mock_random):
        mock_random.return_value = 0.5
        self.atm.withdraw_cash(self.card_num, "0000", 100)
        self.atm.withdraw_cash(self.card_num, "0000", 100)
        res = self.atm.withdraw_cash(self.card_num, "0000", 100)
        self.assertEqual(res, "Error: Card Blocked (Maximum attempts reached)")

    @patch('bank_server.random.random')
    def test_bb04_blocked_card_usage(self, mock_random):
        mock_random.return_value = 0.5
        self.card.is_blocked = True
        res = self.atm.withdraw_cash(self.card_num, self.pin, 100)
        self.assertEqual(res, "Transaction Rejected: Card is Blocked")

    @patch('bank_server.random.random')
    def test_bb05_amount_zero(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 0)
        self.assertEqual(res, "Error: Invalid Amount")

    @patch('bank_server.random.random')
    def test_bb06_negative_amount(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, -100)
        self.assertEqual(res, "Error: Invalid Amount")

    @patch('bank_server.random.random')
    def test_bb07_amount_99(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 99)
        self.assertEqual(res, "Error: Invalid Denomination")

    @patch('bank_server.random.random')
    def test_bb08_amount_100(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 100)
        self.assertEqual(res, "Success: Transaction Complete")

    @patch('bank_server.random.random')
    def test_bb09_amount_101(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 101)
        self.assertEqual(res, "Error: Invalid Denomination")

    @patch('bank_server.random.random')
    def test_bb10_non_multiple_of_100(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 150)
        self.assertEqual(res, "Error: Invalid Denomination")

    @patch('bank_server.random.random')
    def test_bb11_max_balance(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 1000)
        self.assertEqual(res, "Success: Transaction Complete")

    @patch('bank_server.random.random')
    def test_bb12_above_max_balance(self, mock_random):
        mock_random.return_value = 0.5
        res = self.atm.withdraw_cash(self.card_num, self.pin, 1100)
        self.assertEqual(res, "Error: Insufficient Balance")

    @patch('bank_server.random.random')
    def test_bb13_insufficient_balance(self, mock_random):
        mock_random.return_value = 0.5
        self.account.balance = 200
        res = self.atm.withdraw_cash(self.card_num, self.pin, 500)
        self.assertEqual(res, "Error: Insufficient Balance")

    @patch('bank_server.random.random')
    def test_bb14_atm_out_of_cash(self, mock_random):
        mock_random.return_value = 0.5
        self.atm.cash_inventory = 0
        res = self.atm.withdraw_cash(self.card_num, self.pin, 100)
        self.assertEqual(res, "Error: ATM Out of Cash")

    @patch('bank_server.random.random')
    def test_bb15_atm_insufficient_cash(self, mock_random):
        mock_random.return_value = 0.5
        self.atm.cash_inventory = 400
        res = self.atm.withdraw_cash(self.card_num, self.pin, 500)
        self.assertEqual(res, "Error: ATM Insufficient Cash")

    @patch('bank_server.random.random')
    def test_bb16_full_success(self, mock_random):
        mock_random.return_value = 0.5
        self.account.balance = 5000
        self.atm.cash_inventory = 10000
        res = self.atm.withdraw_cash(self.card_num, self.pin, 2000)
        self.assertEqual(res, "Success: Transaction Complete")

if __name__ == '__main__':
    unittest.main()
