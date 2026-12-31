## Pattern choices and reasoning
The five patterns used within this project are **Singleton**, **Adapter**, 
**Observer**, **Strategy**, and **Decorator**.  

The **Singleton Pattern** was chosen for the Balance class to ensure there was 
only one balance register throughout the application execution. 
`Balance.get_instance()` returns one shared object. The trade-off is **global 
state**: tests must call `reset()`, and registered observers persist unless 
removed.  

The **Adapter Pattern** was used because we needed to accommodate transactions 
that came from external sources and did not conform to the application's 
internal transaction format. `TransactionAdapter` converts 
`ExternalFreelanceIncome` into a `Transaction`, so `Balance` needs no 
knowledge of external formats. The cost is an extra layer, and a differently 
shaped source would need its own adapter.  

The **Observer Pattern** was implemented to provide information when 
the balance was updated and check for balance value under a certain threshold. 
Using the Observer Pattern made it easier to implement other monitoring 
later when the application adds other functionality and scales. 
`PrintObserver` and `LowBalanceAlertObserver` react to changes without 
`Balance` knowing what they do. The trade-off is that the flow is less 
obvious, since output comes from the objects registered elsewhere.  

The **Strategy Pattern** was chosen to allow for easier addition of new 
transaction types - such as if there were tax related calculations or 
special transactions where an amount needed to be broken into set categories 
like taxing or discounts, etc.  The trade-off on this one is that it is more 
code than the if/else for two transaction types, but new transaction types 
will now be easier to implement. `BalanceStrategy` is the abstract class from 
which `ExpenseStrategy` and `IncomeStrategy` are derived. The `StrategyRegistry` 
class provides an easy to manage dictionary to allow mapping of 
`TransactionCategory` objects to the `BalanceStrategy`-based classes. Putting 
that registry in the `balance_strategy.py` module makes it easier to maintain. 
The `BalanceCalculator` class provides the wrapper to calling the set 
strategy class.  

The **Decorator Pattern** was utilized to add the wrapper 
`validate_amount()` which rejects non-positive or non-finite amounts before 
`Balance.apply_transaction()` changes the balance. It keeps validation separate 
from balance logic. The trade-off is that an invalid `Transaction` can still 
be created, and other code that uses one must validate it itself.  

## Challenges
My first `get_instance()` used `super().__new__()`, which skipped `__init__` 
and left the balance unset. Testing a singleton was also tricky, because 
state carried over between tests.  

## Running the app
Running the app with `python main.py` from the `starter` folder produces the 
following output:

```
Starting Balance = $0.00

Low Balance Alert has been set to $60.00.
Balance has been updated to $100.00 with an Income transaction of $100.00.
Balance has been updated to $50.00 with an Expense transaction of $50.00.
ALERT! Balance is below threshold of $60.00.
Balance has been updated to $250.00 with an Income transaction of $200.00.
Balance has been updated to $175.00 with an Expense transaction of $75.00.
Balance has been updated to $1375.00 with an Income transaction of $1200.00.

Final Balance = $1375.00
```

## Unittest coverage  
  
| Name                                      | Stmts | Miss | Branch | BrPart | Cover | Missing |
|:------------------------------------------|------:|-----:|-------:|-------:|------:|:--------|
| `balance/__init__.py`                     |     0 |    0 |      0 |      0 |  100% |         |
| `balance/balance.py`                      |    37 |    0 |     10 |      0 |  100% |         |
| `balance/balance_observer.py`             |    19 |    0 |      2 |      0 |  100% |         |
| `balance/balance_strategy.py`             |    25 |    0 |      2 |      0 |  100% |         |
| `balance/validation.py`                   |    11 |    0 |      2 |      0 |  100% |         |
| `transaction/__init__.py`                 |     0 |    0 |      0 |      0 |  100% |         |
| `transaction/external_income_transaction.py` |  6 |    0 |      0 |      0 |  100% |         |
| `transaction/transaction.py`              |    11 |    0 |      2 |      0 |  100% |         |
| `transaction/transaction_adapter.py`      |    11 |    0 |      0 |      0 |  100% |         |
| `transaction/transaction_category.py`     |     4 |    0 |      0 |      0 |  100% |         |
| **TOTAL**                                 | **124** | **0** | **18** | **0** | **100%** |     |