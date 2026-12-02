# CS50P Python Practice Sets

A topic-organized collection of Python exercises completed while studying [CS50's Introduction to Programming with Python (CS50P)](https://cs50.harvard.edu/python/). Each script focuses on a small problem, making it easy to review a concept, run an example, and experiment with a solution.

> **Project type:** Independent learning exercises, not a single installable application.

## What you'll learn

The exercises provide practice with:

- Variables, expressions, functions, and formatted output
- String methods, user input, and numeric conversions
- Boolean logic, conditional branching, and validation
- Loops, counters, and processing repeated input
- Exceptions and handling invalid data
- Modules, packages, command-line arguments, and HTTP APIs

## Repository layout

| Directory | Topics |
| --- | --- |
| `variables_and_functions/` | Functions, strings, arithmetic, and input/output |
| `conditionals/` | Comparisons, Boolean logic, branching, and file extensions |
| `loops/` | Iteration, string processing, and input validation |
| `exceptions/` | Exception handling, numeric input, and date processing |
| `libraries/` | Python modules, third-party packages, and API examples |
| `libraries/lecture/` | Supporting examples for modules, packages, and APIs |
| `unit_tests/` | Pytest suites for selected exercises, organized by topic |

## Exercise guide

### Variables and functions

| Exercise | Practice |
| --- | --- |
| `einstien.py` | Calculate energy using mass and the speed of light |
| `faces.py` | Convert text emoticons into emoji |
| `indoor.py` | Normalize text to lowercase |
| `playback.py` | Replace spaces to simulate slower playback |
| `tip_calculator.py` | Convert dollar and percentage inputs, then calculate a tip |

### Conditionals

| Exercise | Practice |
| --- | --- |
| `deep_thought.py` | Check an answer against accepted variations |
| `extensions.py` | Identify a file type from its extension |
| `home_federal_savings_bank.py` | Determine a response based on a greeting |
| `math_interpreter.py` | Parse and evaluate a simple arithmetic expression |
| `meal_time.py` | Convert a time to determine the corresponding meal |

### Loops

| Exercise | Practice |
| --- | --- |
| `CamelCase.py` | Convert camelCase text to snake_case |
| `Just_setting_up_my_twttr.py` | Remove vowels from text |
| `coke_machine.py` | Simulate inserting coins and calculating change |
| `nutritions_facts.py` | Look up calorie information for a fruit |
| `vanity_plates.py` | Validate a license plate against formatting rules |

### Exceptions and data processing

| Exercise | Practice |
| --- | --- |
| `Felipes_aqueria.py` | Build and total an order from menu items |
| `fuel_guage.py` | Convert a fraction to a fuel percentage |
| `grocery_list.py` | Count and display entered grocery items |
| `outdated.py` | Parse a date and display it in a standardized format |

### Libraries

| Exercise | Practice |
| --- | --- |
| `adieu.py` | Format a list of names as a farewell |
| `bitcoin.py` | Retrieve a Bitcoin price and calculate a requested value |
| `emojize.py` | Convert emoji aliases in input text |
| `FIGlet.py` | Render text using an ASCII-art font |
| `guess.py` | Play a number-guessing game |
| `professor.py` | Practice arithmetic with generated questions |

The `libraries/lecture/` folder contains additional examples:

| Exercise | Practice |
| --- | --- |
| `api_calls.py` | Search for artwork using an HTTP API |
| `modules.py` | Explore standard-library modules and command-line arguments |
| `packages.py` | Use text-to-speech functionality from a package |
| `say.py` | Generate terminal output with a package |

## Getting started

Install **Python 3** and use a terminal. Check that Python is available:

```bash
python --version
```

Clone the repository and change into the project directory:

```bash
git clone https://github.com/mahtabhussainofficial/CS50_python_practice_sets.git
cd CS50_python_practice_sets
```

Run any exercise by providing its path to Python:

```bash
python conditionals/meal_time.py
```

Many programs prompt for input in the terminal. Use the script's path and filename exactly as shown in the repository; capitalization matters on some operating systems.

## Optional dependencies

Most exercises use only Python's standard library. The following selected exercises need third-party packages:

| Exercise | Package |
| --- | --- |
| `libraries/adieu.py` | `inflect` |
| `libraries/bitcoin.py`, `libraries/lecture/api_calls.py` | `requests` |
| `libraries/emojize.py` | `emoji` |
| `libraries/FIGlet.py` | `pyfiglet` |
| `libraries/lecture/packages.py` | `pyttsx3` |
| `libraries/lecture/say.py` | `cowsay` |
| `unit_tests/` | `pytest` (to run the test suite) |

Install only the package needed for the exercise you want to run. For example:

```bash
python -m pip install requests
```

The API examples also require an internet connection. No third-party package is needed to run the exercises outside this list.

## Running the tests

Install `pytest` if needed, then run the test suite from the repository root:

```bash
python -m pip install pytest
python -m pytest
```

## Suggested study workflow

1. Choose an exercise from the topic you are studying.
2. Read the script and identify its inputs, expected output, and edge cases.
3. Run it from the terminal and try both valid and invalid inputs.
4. Change the implementation or test additional examples to reinforce the concept.

## Learning resources

- [CS50P course](https://cs50.harvard.edu/python/)
- [Python documentation](https://docs.python.org/3/)

This repository documents an ongoing learning process. Solutions may evolve as concepts are revisited and improved.
