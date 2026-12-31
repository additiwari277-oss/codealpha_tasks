# CodeAlpha Python Programming Assignment

## Project Report

### 1. Introduction

This project contains four independent command-line applications developed
as part of a Python programming assignment. The applications demonstrate
fundamental programming concepts, including input validation, conditional
logic, loops, functions, file handling, and automated testing. The project
uses only the Python standard library and does not require third-party
packages.

### 2. Project Objectives

The objectives of this assignment are to:

- Develop small, usable applications in Python.
- Practice handling user input and invalid data.
- Apply core programming concepts to practical tasks.
- Verify program behavior with automated tests.

### 3. Project Structure

| File | Description |
| --- | --- |
| `hangman.py` | Runs a Hangman word-guessing game. |
| `stock_portfolio.py` | Calculates a portfolio value using sample stock prices. |
| `task_automation.py` | Moves eligible `.jpg` files between folders. |
| `chatbot.py` | Provides responses to a limited set of text inputs. |
| `test_tasks.py` | Contains automated tests for the applications. |

### 4. Requirements and Setup

- Python 3.8 or newer
- A terminal or command prompt

Download or clone the project and navigate to its directory. No separate
installation or build process is required. Confirm that Python is available
by running:

```text
python --version
```

If the system uses the Python launcher, use `py` in place of `python` in the
commands below.

### 5. Application Descriptions

#### 5.1 Hangman

The game selects a word at random from the built-in list: `python`,
`hangman`, `computer`, `programming`, or `keyboard`. The player enters one
letter per guess. Invalid input and repeated guesses do not use an attempt;
six incorrect guesses end the round. At the end of each round, entering `y`
or `yes` starts another round. Any other response exits the game.

#### 5.2 Stock Portfolio Tracker

The user enters stock tickers and positive whole-share quantities. Entering
`done` ends input. After each valid purchase, the user can choose whether to
add another stock. Repeated entries for the same ticker are combined, and
the program displays each position and the total portfolio value.

The application uses the following built-in example prices:

| Ticker | Sample price per share |
| --- | ---: |
| AAPL | $180.00 |
| TSLA | $250.00 |
| GOOGL | $140.00 |
| MSFT | $420.00 |
| AMZN | $185.00 |

These values are static examples; they are not live market data or investment
advice.

#### 5.3 JPG File Automation

The program examines files directly inside a specified source folder and
moves files with a `.jpg` extension to a destination folder. It does not
search subfolders, and extension matching is case-insensitive. Other file
types are left in place. If a file with the same name already exists at the
destination, the source file is reported as skipped and the existing file is
not replaced. The destination folder is created when necessary.

#### 5.4 Basic Chatbot

The chatbot includes more than 100 prepared replies covering greetings,
common questions, Python and technology topics, thanks, jokes, and farewells.
For example, it responds to `what are you doing`. Matching ignores
capitalization and surrounding whitespace. Before each reply, it displays a
typing animation that lasts two seconds. Unrecognized input receives a
general fallback response.

### 6. Running the Applications

Run the interactive applications from the project directory:

```text
python hangman.py
python stock_portfolio.py
python chatbot.py
```

The file automation program prompts for a source folder and a destination
folder. Run it with:

```text
python task_automation.py
```

Enter each folder path when prompted. Paths containing spaces do not need
quotation marks.

### 7. Testing

Run the automated test suite from the project directory:

```text
python -m unittest -v
```

The tests cover Hangman win and loss behavior, portfolio calculations and
input validation, JPG file movement, and chatbot responses. File automation
tests use temporary folders and do not modify personal files.

### 8. Conclusion

This assignment brings together several introductory Python applications
and a corresponding test suite. Each program focuses on a distinct task,
while the tests provide a repeatable way to verify important behavior.
