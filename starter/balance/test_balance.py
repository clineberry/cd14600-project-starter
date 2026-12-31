import unittest
from balance.balance import (
    Balance,
    BalanceCalculator,
    ExpenseStrategy,
    IncomeStrategy
)
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from unittest.mock import Mock


class BalanceTestCase(unittest.TestCase):
    """Shared fixture. No tests here"""

    def setUp(self):
        self.balance = Balance.get_instance()
        self.balance.reset()


class TestBalance(BalanceTestCase):

    def test_initial_balance(self):
        self.assertEqual(self.balance.get_balance(), 0.0)

    def test_singleton_instance(self):
        balance1 = Balance.get_instance()
        balance2 = Balance.get_instance()
        self.assertIs(balance1, balance2)

    def test_apply_transaction_income(self):
        t = Transaction(150, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)
        self.assertEqual(self.balance.get_balance(), 150)

    def test_apply_transaction_expense(self):
        t = Transaction(60, TransactionCategory.EXPENSE)
        self.balance.apply_transaction(t)
        self.assertEqual(self.balance.get_balance(), -60)

    def test_apply_transaction_invalid_category(self):
        t = Transaction(100, "FakeCategory")
        with self.assertRaises(ValueError):
            self.balance.apply_transaction(t)

    def test_reset(self):
        t = Transaction(100, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)
        t.amount = 50.0
        t.category = TransactionCategory.EXPENSE
        self.balance.apply_transaction(t)
        self.balance.reset()
        self.assertEqual(self.balance.get_balance(), 0.0)

    def test_summary(self):
        t = Transaction(10, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)

        self.assertEqual(self.balance.summary(), "Balance = $10.00")

    def test_direct_instantiation_raises(self):
        with self.assertRaises(RuntimeError):
            Balance()

    def test_observer_is_registered_only_once(self):
        observer = Mock()
        self.addCleanup(self.balance.unregister_observer, observer)
        self.balance.register_observer(observer)
        self.balance.register_observer(observer)

        t = Transaction(10, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)

        observer.update.assert_called_once_with(10, t)

    def test_unregistered_observer_is_not_notified(self):
        observer = Mock()
        self.balance.register_observer(observer)
        self.balance.unregister_observer(observer)

        t = Transaction(10, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)

        observer.update.assert_not_called()

    def test_unregistered_observer_is_ignored(self):
        """
        Test that calling unregister_observer with an observer
        that's never been registered does not affect observers that
        were registered
        """
        registered = Mock()
        self.balance.register_observer(registered)
        self.addCleanup(self.balance.unregister_observer, registered)

        self.balance.unregister_observer(Mock())  # never registered

        t = Transaction(10, TransactionCategory.INCOME)
        self.balance.apply_transaction(t)

        registered.update.assert_called_once_with(10, t)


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


if __name__ == "__main__":
    unittest.main()
