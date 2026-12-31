# transaction.py

from transaction.transaction_category import TransactionCategory


class Transaction:
    """Represents a financial transaction with an amount and category."""

    def __init__(self, amount: int | float, category: TransactionCategory):
        self.amount = amount
        self.category = category

    def __str__(self):
        return (
            f"Transaction(${self.amount:.2f}, "
            f"category='{self.category}')"
        )

    def __eq__(self, other):
        if not isinstance(other, Transaction):
            return NotImplemented
        return (self.amount, self.category) == (other.amount, other.category)
