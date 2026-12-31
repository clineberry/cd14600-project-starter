# balance_strategy.py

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


class StrategyRegistry:
    """
    When adding any new strategy, be sure to update the
    this dictionary appropriately
    """
    _strategies = {
        TransactionCategory.INCOME: IncomeStrategy(),
        TransactionCategory.EXPENSE: ExpenseStrategy(),
    }

    @classmethod
    def get_strategy(cls, category: TransactionCategory):
        strategy = cls._strategies.get(category)
        if strategy is None:
            raise ValueError(
                "Invalid TransactionCategory supplied: "
                f"{category}"
            )
        return strategy


class BalanceCalculator:
    def __init__(self, strategy: BalanceStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: BalanceStrategy):
        self._strategy = strategy

    def apply_transaction(self, balance, transaction: Transaction):
        return self._strategy.calculate(balance, transaction.amount)
