from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class BankAccount:
    balance: int

    def withdraw(self, amount: int) -> bool:
        if amount <= 0 or amount % 10 != 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

    def deposit(self, amount: int) -> bool:
        if amount <= 0 or amount % 10 != 0:
            return False
        self.balance += amount
        return True


@dataclass
class User:
    username: str
    pin: str
    account: BankAccount
    transactions: List[str] = field(default_factory=list)

    def check_pin(self, pin: str) -> bool:
        return self.pin == pin

    def change_pin(self, new_pin: str) -> bool:
        if len(new_pin) != 4 or not new_pin.isdigit() or new_pin == self.pin:
            return False
        self.pin = new_pin
        return True

    def add_transaction(self, transaction: str) -> None:
        self.transactions.append(transaction)

    def transaction_history(self) -> List[str]:
        return list(self.transactions)

    def record(self, message: str) -> None:
        self.add_transaction(
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}"
        )
