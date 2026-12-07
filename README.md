# Python_Projects

A collection of beginner-to-intermediate Python projects built while learning Python and Generative AI. Each project focuses on a core programming concept: functions, modules, input validation and clean code structure.

## Projects

| Project | File(s) | Description |
|---|---|---|
| ATM Simulator | `Atm_code.py` | Console-based ATM with PIN check, balance enquiry, deposit and withdrawal |
| Login System | `Login_code.py` | Console login with user accounts and password reset |
| Calculator | `calc.py`, `calculator_code.py` | Calculation functions, reused by the ATM project as a module |
| App | `app.py` | Main entry-point script (add a one-line description) |
| Notebook | `notebook.ipynb` | Practice and experiments in Jupyter |

## ATM Simulator

A simple banking simulation that runs in the terminal.

**Features**
- PIN verification before access
- Check account balance
- Deposit money with amount validation
- Withdraw money with checks for invalid amounts and insufficient balance
- Calculation logic kept separate in `calc.py` and imported as a module

**Concepts practised:** functions, dictionaries, `if / elif / else`, f-strings, importing your own modules, input validation.

**Sample session**
```
Enter your PIN: 1234
Welcome Vikram Prabakaran!
1. Check Balance
2. Deposit
3. Withdraw
4. Exit
```
> Update this block to match your program's real output.

## Login System

A simple login program that stores users in a dictionary.

**Features**
- Log in with a username and password
- Reset a forgotten password
- Shows "Invalid Information" when details do not match

**Concepts practised:** dictionaries, `input()`, `if / else`, user authentication logic.

> Sample data only. Never store real passwords in plain text.

## Getting Started

### Prerequisites
- Python 3.9 or newer ([download](https://www.python.org/downloads/))

### Run a project
```bash
# 1. Clone the repository
git clone git@github.com:VikramPrabakaran/Python_Projects.git

# 2. Go into the project folder
cd Python_Projects/python-project

# 3. Run a project
python3 Atm_code.py
python3 Login_code.py
```

The ATM imports `calc.py`, so keep both files in the same folder.

## Project Structure
```
Python_Projects/
├── python-project/
│   ├── Atm_code.py
│   ├── Login_code.py
│   ├── calc.py
│   ├── calculator_code.py
│   ├── app.py
│   └── notebook.ipynb
└── README.md
```

## Notes
- All account numbers, names, PINs and passwords in these programs are **sample data** for learning only. No real information is used.

## Roadmap
- [ ] Add multiple user accounts
- [ ] Save data to a file or database (SQL)
- [ ] Hash passwords instead of storing plain text
- [ ] Add transaction history
- [ ] Add unit tests with `pytest`
- [ ] Build a simple GUI or web version

## About Me

**Vikram Prabakaran**, Chennai, India
Learning Python, SQL and Generative AI, with a focus on moving into an IT role.
- GitHub: [@VikramPrabakaran](https://github.com/VikramPrabakaran)

Feedback and suggestions are welcome. Feel free to open an issue.
