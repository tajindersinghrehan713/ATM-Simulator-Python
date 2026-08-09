from atm.atm import ATM
from atm.file_manager import FileManager
from atm.repository import UserRepository


def main():
    file_manager = FileManager()
    repository = UserRepository(file_manager)
    atm = ATM(repository, file_manager)
    atm.run()


if __name__ == "__main__":
    main()
