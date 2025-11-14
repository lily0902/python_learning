class BankAccount:
    MIN_BALANCE = 100

    def __init__(
        self,
    ):
        self._balance = 0.0

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if self._is_valid_amount(amount):
            self._balance += amount
            self.__log_transaction("deposit", amount)
        else:
            raise ValueError("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        self.__log_transaction("withdraw", amount)

    def _is_valid_amount(self, amount):
        return amount > 0

    def __log_transaction(self, transaction_type, amount):
        print(
            f"Logging {transaction_type } of ${amount}. New balance: ${self._balance}."
        )


account = BankAccount()
print(account.balance)
account.deposit(2)
account.withdraw(1.99)
