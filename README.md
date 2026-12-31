# Personal Finance Manager — Design Patterns Project

A small Python application that tracks a balance from income and expense
transactions, including income from an external freelance platform.

## Design Patterns

| Pattern   | Where                                             |
|-----------|---------------------------------------------------|
| Singleton | `Balance` (`balance/balance.py`)                  |
| Adapter   | `TransactionAdapter` (`transaction/transaction_adapter.py`) |
| Observer  | `PrintObserver`, `LowBalanceAlertObserver` (`balance/balance_observer.py`) |
| Strategy  | `IncomeStrategy`, `ExpenseStrategy` (`balance/balance_strategy.py`) |
| Decorator | `validate_amount` (`balance/validation.py`) |

See [REFLECTION.md](REFLECTION.md) for the reasoning and trade-offs.

## Getting Started

Requires Python 3.10 or later. The application has no third-party dependencies.

```bash
git clone https://github.com/clineberry/cd14600-project-starter.git
cd cd14600-project-starter/starter
python main.py
```

## Testing

Run these from the `starter` folder:

```bash
python -m unittest discover
python -m unittest balance/test_balance_observer.py   # a single file
```

Optional coverage report:

```bash
pip install coverage
coverage run --branch -m unittest discover
coverage report -m
```

## License

[License](LICENSE.txt)