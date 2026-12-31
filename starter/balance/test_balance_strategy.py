from balance.balance_strategy import (
    BalanceCalculator,
    ExpenseStrategy,
    IncomeStrategy,
)
from balance.test_balance import BalanceTestCase
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TestBalanceCalculator(BalanceTestCase):
    def test_set_strategy(self):
        calculator = BalanceCalculator(IncomeStrategy())
        calculator.set_strategy(ExpenseStrategy())
        t = Transaction(25, TransactionCategory.EXPENSE)
        self.assertEqual(calculator.apply_transaction(100, t), 75)

    def test_income_strategy(self):
        t = Transaction(100, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)
        self.assertEqual(self.balance.get_balance(), 100.0)

    def test_expense_strategy(self):
        t = Transaction(100, TransactionCategory.EXPENSE)
        self.balance.apply_transaction(t)
        self.assertEqual(self.balance.get_balance(), -100.0)
