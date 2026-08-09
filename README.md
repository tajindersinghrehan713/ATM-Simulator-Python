# ATM Simulator - Object-Oriented Python Project

A console-based ATM simulator refactored from the original single-file `atm.py` program into a **multi-file, object-oriented Python project**.

## Features

- User login with username and PIN
- Maximum of 3 PIN attempts
- Account balance / statement
- Withdraw money
- Lodge (deposit) money
- Change PIN
- Transaction history
- Persistent data using JSON file handling
- Transaction logging using a text file
- Separate classes and modules
- Unit tests using Python's built-in `unittest`
- No third-party dependencies

## Project Structure

```text
atm_simulator_oop/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── atm/
│   ├── __init__.py
│   ├── atm.py
│   ├── file_manager.py
│   ├── models.py
│   └── repository.py
│
├── data/
│   └── users.json
│
├── logs/
│   └── transactions.log
│
└── tests/
    └── test_atm.py
```

## OOP Concepts Used

### 1. Encapsulation
Bank account operations are contained inside the `BankAccount` class.

### 2. Classes and Objects
The project uses separate classes for:
- `BankAccount`
- `User`
- `FileManager`
- `UserRepository`
- `ATM`

### 3. Abstraction
The `ATM` class hides the details of login, withdrawals, deposits, PIN changes, and menu handling from `main.py`.

### 4. Composition
A `User` has a `BankAccount`, and the `ATM` works with a `UserRepository` and `FileManager`.

## File Handling

The project uses:

- `data/users.json` to store usernames, PINs, balances, and transaction history.
- `logs/transactions.log` to store ATM activity.

This means balance and PIN changes remain available after restarting the program.

> **Educational note:** PINs are stored as plain text to keep the project simple. A production ATM would never store PINs this way and would use secure authentication and encrypted storage.

## Default Login Details

| Username | PIN | Starting Balance |
|---|---:|---:|
| user1 | 1111 | €1000 |
| user2 | 2222 | €2000 |
| user3 | 3333 | €3000 |

## How to Run

Open a terminal in the project folder and run:

```bash
python main.py
```

or:

```bash
python3 main.py
```

## How to Run Tests

```bash
python -m unittest discover -s tests -v
```

## ATM Menu

```text
Statement (S)
Withdraw  (W)
Lodgement (L)
Change PIN (P)
History   (H)
Quit      (Q)
```

Withdrawals and deposits must be in multiples of **€10**, matching the behavior of the original project.

## GitHub Setup

Create a new GitHub repository, then run:

```bash
git init
git add .
git commit -m "Refactor ATM simulator using OOP and file handling"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

## Original Project

This project is based on the original `atm.py` program supplied for the assignment. The original program used lists for users, PINs, and balances; this version replaces that approach with classes, persistence, and separate modules.

## License

This project is intended for educational use.
