"""This module serves as the entry point for the program."""
from balance.balance import Balance
from balance.balance_observer import LowBalanceAlertObserver
from balance.balance_observer import PrintObserver
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.transaction_adapter import TransactionAdapter
from transaction.external_income_transaction import ExternalFreelanceIncome


def main():
    # Create balance book
    book = Balance.get_instance()

    print(f"\nStarting {book.summary()}\n")

    # add observers to the book
    book_observer = PrintObserver()
    book.register_observer(book_observer)

    book_lbao = LowBalanceAlertObserver(threshold=60)
    book.register_observer(book_lbao)

    # reset the balance to 0
    book.reset()

    # Create standard transactions
    transactions = [
        Transaction(100, TransactionCategory.INCOME),
        Transaction(50, TransactionCategory.EXPENSE),
        Transaction(200, TransactionCategory.INCOME),
        Transaction(75, TransactionCategory.EXPENSE),
    ]

    # Create an external income transaction (via Adapter pattern)
    freelance_income = ExternalFreelanceIncome(
        1200,
        "INV-98765", "Mobile App Project"
    )
    adapter = TransactionAdapter(freelance_income)
    adapted_transaction = adapter.to_transaction()

    all_transactions = transactions + [adapted_transaction]

    # Apply all transactions to balance
    for t in all_transactions:
        book.apply_transaction(t)

    print(f"\nFinal {book.summary()}\n")


if __name__ == "__main__":
    main()
