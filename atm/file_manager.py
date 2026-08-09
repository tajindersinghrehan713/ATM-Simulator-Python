import json
from pathlib import Path
from typing import Any


class FileManager:
    """Handles persistent storage using JSON and text log files."""

    def __init__(self, data_file: str = "data/users.json",
                 transaction_log: str = "logs/transactions.log"):
        self.data_file = Path(data_file)
        self.transaction_log = Path(transaction_log)

    def ensure_storage(self) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self.transaction_log.parent.mkdir(parents=True, exist_ok=True)

        if not self.data_file.exists():
            default_data = {
                "users": [
                    {"username": "user1", "pin": "1111", "balance": 1000},
                    {"username": "user2", "pin": "2222", "balance": 2000},
                    {"username": "user3", "pin": "3333", "balance": 3000},
                ]
            }
            self.save_data(default_data)

        if not self.transaction_log.exists():
            self.transaction_log.write_text("", encoding="utf-8")

    def load_data(self) -> dict[str, Any]:
        self.ensure_storage()
        with self.data_file.open("r", encoding="utf-8") as file:
            return json.load(file)

    def save_data(self, data: dict[str, Any]) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        with self.data_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def append_transaction(self, username: str, message: str) -> None:
        self.transaction_log.parent.mkdir(parents=True, exist_ok=True)
        with self.transaction_log.open("a", encoding="utf-8") as file:
            file.write(f"{username}: {message}\n")
