# validation.py

import math
from functools import wraps
from transaction.transaction import Transaction


def validate_amount(method):
    """
    Reject transactions whose amount isn't a positive, finite number.
    """
    @wraps(method)
    def wrapper(self, transaction: Transaction):
        amount = transaction.amount
        if (not isinstance(amount, (int, float))
                or not math.isfinite(amount) or amount <= 0):
            raise ValueError(
                f"Invalid amount: {amount!r}"
            )
        return method(self, transaction)
    return wrapper
