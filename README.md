# Calculator

A Python command-line calculator that parses, validates and evaluates mathematical expressions.

## Features

- Integer input and fractional results
- Custom operators and precedence
- Three types of minus: binary, unary and sign
- Nested parentheses
- Spaces and tabs
- Custom exception handling

## Operators

| Operator | Description | Precedence |
| :--- | :--- | :---: |
| `+`, `-` | Addition, subtraction | 1 |
| `*`, `/` | Multiplication, division | 2 |
| `-` | Unary minus | 2.5 |
| `^` | Power | 3 |
| `%` | Modulo | 4 |
| `$`, `&`, `@` | Maximum, minimum, average | 5 |
| `~`, `!` | Negation, factorial | 6 |
| `-` | Sign minus | 7 |

Operators with equal precedence are evaluated from left to right.

## Usage

Requires Python 3.14.

```bash
python calculatorMain.py
```

Example:

```text
Enter Expression: 2+5*3
17.0
```

## Tests

The project includes 117 pytest tests covering simple expressions, complex expressions, invalid input and edge cases.

```bash
pip install pytest
python -m pytest -v
```

## Test Results

```text
117 passed in 0.43s
```