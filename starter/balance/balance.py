# balance.py

from abc import ABC, abstractmethod
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class BalanceStrategy(ABC):
    @abstractmethod
    def calculate(self, balance, amount):  # pragma: no cover
        pass


class IncomeStrategy(BalanceStrategy):
    def calculate(self, balance, amount):
        return balance + amount


class ExpenseStrategy(BalanceStrategy):
    def calculate(self, balance, amount):
        return balance - amount


class BalanceCalculator:
    def __init__(self, strategy: BalanceStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: BalanceStrategy):
        self._strategy = strategy

    def apply_transaction(self, balance, transaction: Transaction):
        return self._strategy.calculate(balance, transaction.amount)


class Balance:
    """Singleton to track the balance."""

    _instance = None
    _token = object()

    _strategies = {
        TransactionCategory.INCOME: IncomeStrategy(),
        TransactionCategory.EXPENSE: ExpenseStrategy(),
    }

    def __init__(self, token=None):
        """Initialize the balance. Prevent direct instantiation."""
        if token is not Balance._token:
            raise RuntimeError("Use Balance.get_instance() instead.")
        self._balance = 0.0
        self._observers = []

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls(cls._token)
        return cls._instance

    def reset(self):
        """Reset the net balance to zero."""
        self._balance = 0.0

    def apply_transaction(self, transaction: Transaction):
        """
        Apply a Transaction object to update the balance

        Args:
            transaction(Transaction): The transaction to apply.
        """
        strategy = self._strategies.get(transaction.category)
        if strategy is None:
            raise ValueError(
                "Invalid TransactionCategory supplied: "
                f"{transaction.category}"
            )
        calculator = BalanceCalculator(strategy)
        self._balance = calculator.apply_transaction(
            self._balance,
            transaction
        )
        self._notify(transaction)

    def get_balance(self):
        """Get the current net balance."""
        return self._balance

    def summary(self):
        """Return a summary string of the net balance."""
        return f"Balance = ${self._balance:.2f}"

    def register_observer(self, observer):
        """Register observers for changes in this class"""
        if observer not in self._observers:
            self._observers.append(observer)

    def unregister_observer(self, observer):
        """Remove an observer"""
        if observer in self._observers:
            self._observers.remove(observer)

    def _notify(self, transaction):
        """send notifications to observers"""
        for o in self._observers:
            o.update(self._balance, transaction)
