# balance_observer.py

class IBalanceObserver:
    def update(self, balance, transaction):
        """Handle balance updates."""
        raise NotImplementedError("Subclasses must implement update method.")


class PrintObserver(IBalanceObserver):
    def update(self, balance, transaction):
        """Print balance update message."""
        print(f"Balance has been updated to ${balance:.2f} "
              f"with an {transaction.category.value} transaction of "
              f"${transaction.amount:.2f}.")


class LowBalanceAlertObserver(IBalanceObserver):
    def __init__(self, threshold):
        self.threshold = threshold
        self._alert_triggered = False
        print(f"Low Balance Alert has been set to ${self.threshold:.2f}.")

    def update(self, balance, transaction):
        """Alert if balance drops below threshold."""
        if balance < self.threshold:
            self._alert_triggered = True
            print(
                f"ALERT! Balance is below threshold of ${self.threshold:.2f}."
            )
        else:
            self._alert_triggered = False

    @property
    def alert_triggered(self):
        return self._alert_triggered
