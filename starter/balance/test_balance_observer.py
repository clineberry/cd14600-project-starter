import io
import unittest
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from balance.balance import Balance
from balance.balance_observer import (
    IBalanceObserver,
    LowBalanceAlertObserver,
    PrintObserver
)
from contextlib import redirect_stdout


class TestLowBalanceAlertObserver(unittest.TestCase):

    def setUp(self):
        self.balance = Balance.get_instance()
        self.balance.reset()

    def test_alert_triggers_on_low_balance(self):
        observer = LowBalanceAlertObserver(threshold=50)
        self.addCleanup(self.balance.unregister_observer, observer)
        self.balance.register_observer(observer)

        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME))
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE))
        self.assertTrue(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(100, TransactionCategory.INCOME))
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE))
        self.assertFalse(observer.alert_triggered)

        self.balance.apply_transaction(
            Transaction(60, TransactionCategory.EXPENSE))
        self.assertTrue(observer.alert_triggered)

    def test_base_observer_requires_update(self):
        with self.assertRaises(NotImplementedError):
            IBalanceObserver().update(0, None)

    def test_print_observer_prints_update(self):
        t = Transaction(10, TransactionCategory.INCOME)

        with redirect_stdout(io.StringIO()) as output:
            PrintObserver().update(150, t)

        self.assertEqual(
            output.getvalue(),
            "Balance has been updated to $150.00 "
            f"with an {TransactionCategory.INCOME.value} "
            "transaction of $10.00.\n"
        )


if __name__ == "__main__":
    unittest.main()
