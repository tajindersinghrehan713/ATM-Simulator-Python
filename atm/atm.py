import getpass

from atm.file_manager import FileManager
from atm.models import User
from atm.repository import UserRepository


class ATM:
    """Controls login, menu interaction, banking operations, and persistence."""

    MAX_PIN_ATTEMPTS = 3

    def __init__(self, repository: UserRepository, file_manager: FileManager):
        self.repository = repository
        self.file_manager = file_manager
        self.current_user: User | None = None

    def run(self) -> None:
        self.show_header()

        user = self.login()
        if user is None:
            return

        self.current_user = user
        print(f"\nLOGIN SUCCESSFUL, CONTINUE")
        print(f"{user.username.capitalize()}, welcome to ATM")
        print("--------------------------------")

        while True:
            choice = self.show_menu()
            if choice == "s":
                self.show_statement()
            elif choice == "w":
                self.withdraw()
            elif choice == "l":
                self.deposit()
            elif choice == "p":
                self.change_pin()
            elif choice == "h":
                self.show_history()
            elif choice == "q":
                self.logout()
                break
            else:
                print("RESPONSE NOT VALID")

    @staticmethod
    def show_header() -> None:
        print("--------------------------------")
        print("         ATM SYSTEM")
        print("--------------------------------")

    def login(self) -> User | None:
        while True:
            username = input("\nENTER USER NAME: ").strip().lower()
            user = self.repository.get_user(username)

            if user is None:
                print("INVALID USERNAME")
                continue

            for attempt in range(self.MAX_PIN_ATTEMPTS):
                pin = getpass.getpass("PLEASE ENTER PIN: ")

                if user.check_pin(pin):
                    user.record("Successful login")
                    self.file_manager.append_transaction(
                        user.username, "Successful login"
                    )
                    return user

                remaining = self.MAX_PIN_ATTEMPTS - attempt - 1
                if not pin.isdigit() or len(pin) != 4:
                    print("PIN CONSISTS OF 4 DIGITS")
                else:
                    print("INVALID PIN")

                if remaining:
                    print(f"Attempts remaining: {remaining}")

            print("3 UNSUCCESSFUL PIN ATTEMPTS, EXITING")
            print("!!!!! YOUR CARD HAS BEEN LOCKED !!!!!")
            return None

    def show_menu(self) -> str:
        return input(
            "\nSELECT FROM FOLLOWING OPTIONS:\n"
            "Statement__(S)\n"
            "Withdraw___(W)\n"
            "Lodgement__(L)\n"
            "Change PIN_(P)\n"
            "History____(H)\n"
            "Quit_______(Q)\n"
            ": "
        ).strip().lower()

    def show_statement(self) -> None:
        user = self._require_user()
        print(f"{user.username.capitalize()} YOU HAVE {user.account.balance} EURO")

    def withdraw(self) -> None:
        user = self._require_user()
        amount = self._read_amount("ENTER AMOUNT YOU WOULD LIKE TO WITHDRAW: ")

        if amount is None:
            return

        if amount % 10 != 0:
            print("AMOUNT MUST MATCH 10 EURO NOTES")
        elif amount > user.account.balance:
            print("YOU HAVE INSUFFICIENT BALANCE")
        elif user.account.withdraw(amount):
            user.record(f"Withdrawal: €{amount}")
            self.file_manager.append_transaction(
                user.username, f"Withdrawal: €{amount}; Balance: €{user.account.balance}"
            )
            self.repository.save()
            print(f"YOUR NEW BALANCE IS: {user.account.balance} EURO")

    def deposit(self) -> None:
        user = self._require_user()
        amount = self._read_amount("ENTER AMOUNT YOU WANT TO LODGE: ")

        if amount is None:
            return

        if amount % 10 != 0:
            print("AMOUNT MUST MATCH 10 EURO NOTES")
        elif user.account.deposit(amount):
            user.record(f"Deposit: €{amount}")
            self.file_manager.append_transaction(
                user.username, f"Deposit: €{amount}; Balance: €{user.account.balance}"
            )
            self.repository.save()
            print(f"YOUR NEW BALANCE IS: {user.account.balance} EURO")

    def change_pin(self) -> None:
        user = self._require_user()
        new_pin = getpass.getpass("ENTER A NEW PIN: ")

        if not user.change_pin(new_pin):
            print("NEW PIN MUST CONSIST OF 4 DIGITS AND DIFFER FROM PREVIOUS PIN")
            return

        confirm_pin = getpass.getpass("CONFIRM NEW PIN: ")
        if confirm_pin != new_pin:
            # Restore the old PIN by reloading from disk.
            self.repository.load()
            self.current_user = self.repository.get_user(user.username)
            print("PIN MISMATCH")
            return

        user = self.current_user
        user.record("PIN changed")
        self.file_manager.append_transaction(user.username, "PIN changed")
        self.repository.save()
        print("NEW PIN SAVED")

    def show_history(self) -> None:
        user = self._require_user()
        history = user.transaction_history()
        print("\n--- TRANSACTION HISTORY ---")
        if not history:
            print("No transactions recorded.")
            return
        for entry in history:
            print(entry)

    def logout(self) -> None:
        if self.current_user:
            self.current_user.record("Logged out")
            self.file_manager.append_transaction(
                self.current_user.username, "Logged out"
            )
            self.repository.save()
        print("Thank you for using the ATM.")

    def _require_user(self) -> User:
        if self.current_user is None:
            raise RuntimeError("No user is logged in.")
        return self.current_user

    @staticmethod
    def _read_amount(prompt: str) -> int | None:
        try:
            amount = int(input(prompt))
            if amount <= 0:
                print("AMOUNT MUST BE GREATER THAN ZERO")
                return None
            return amount
        except ValueError:
            print("PLEASE ENTER A VALID NUMBER")
            return None
