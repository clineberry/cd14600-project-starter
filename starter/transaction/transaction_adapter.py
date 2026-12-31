# transaction_adapter.py

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TransactionAdapter:
    def __init__(self, external_transaction):
        self.external_transaction = external_transaction

    def to_transaction(self):
        """Convert an external transaction to a standard Transaction."""
        try:
            c = next(t for t in TransactionCategory
                     if t.value.lower() ==
                     self.external_transaction.typ.lower()
                     )
        except StopIteration:
            raise ValueError(
                'External transaction of type: '
                f'{self.external_transaction.typ} is not supported.'
            )
        return Transaction(
            amount=self.external_transaction.amount,
            category=c
        )
