from balance.test_balance import BalanceTestCase
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TestValidation(BalanceTestCase):
    def test_validation_raises_on_negative_amount(self):
        t = Transaction(-10, TransactionCategory.INCOME)
        with self.assertRaises(ValueError):
            self.balance.apply_transaction(t)

        self.assertEqual(self.balance.get_balance(), 0.0)

    def test_validation_raises_on_nan_amount(self):
        t = Transaction(float("nan"), TransactionCategory.INCOME)
        with self.assertRaises(ValueError):
            self.balance.apply_transaction(t)

        self.assertEqual(self.balance.get_balance(), 0.0)

    def test_validation_raises_on_infinity_amount(self):
        t = Transaction(float("inf"), TransactionCategory.INCOME)
        with self.assertRaises(ValueError):
            self.balance.apply_transaction(t)

        self.assertEqual(self.balance.get_balance(), 0.0)

    def test_validation_raises_on_zero_and_string(self):
        for amount in (0, "100"):
            with self.subTest(amount=amount):
                t = Transaction(amount, TransactionCategory.INCOME)
                with self.assertRaises(ValueError):
                    self.balance.apply_transaction(t)
                self.assertEqual(self.balance.get_balance(), 0.0)
