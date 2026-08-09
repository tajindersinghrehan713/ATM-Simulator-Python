from atm.models import BankAccount, User
from atm.file_manager import FileManager


class UserRepository:
    """Loads and saves User objects through FileManager."""

    def __init__(self, file_manager: FileManager):
        self.file_manager = file_manager
        self.users: dict[str, User] = {}
        self.load()

    def load(self) -> None:
        data = self.file_manager.load_data()
        self.users = {
            item["username"].lower(): User(
                username=item["username"],
                pin=item["pin"],
                account=BankAccount(item["balance"]),
                transactions=item.get("transactions", []),
            )
            for item in data.get("users", [])
        }

    def get_user(self, username: str) -> User | None:
        return self.users.get(username.lower())

    def save(self) -> None:
        data = {
            "users": [
                {
                    "username": user.username,
                    "pin": user.pin,
                    "balance": user.account.balance,
                    "transactions": user.transactions,
                }
                for user in self.users.values()
            ]
        }
        self.file_manager.save_data(data)
