# Advanced Mathematical Expression Calculator

A command-line mathematical expression interpreter written in Python. The program parses, validates, and evaluates complex mathematical expressions with support for real numbers, nested parentheses, custom operator precedence, and context-sensitive minus signs.

## Features

- **Real Number & Whitespace Support:** Evaluates integer and floating-point expressions while ignoring spaces and tabs.
- **Custom Operator Precedence:** Strictly enforces the defined precedence hierarchy and evaluates same-precedence operators from left to right.
- **Context-Aware Minus Handling:** Distinguishes between three distinct minus behaviors based on position:
  - **Binary Subtraction (`-`):** Standard subtraction between two operands (precedence 1).
  - **Unary Minus (`-`):** Prefix negation at the start of an expression or immediately following an opening parenthesis `(`.
  - **Sign Minus (`-`):** Signed operands appearing immediately after another operator (e.g., `2+-3`, `2*-(3+4)`), binding directly to the operand before binary operations are evaluated.
- **Tilde & Factorial Rules:** Supports left-unary negation (`~`) and right-unary factorial (`!`) with equal precedence (6), evaluated left-to-right (e.g., `~-3!` evaluates `~(-3)` first, whereas `~--3!` raises an error on negative factorial).
- **Extensible Architecture:** Modular separation between parsing, validation, operator definitions, and precedence configuration so new operators can be added cleanly.
- **Robust Error Handling:** Catches syntax errors, mismatched/empty parentheses, invalid operator sequences, division/modulo by zero, and undefined mathematical operations (such as negative or non-integer factorials) without crashing.

## Supported Operators

| Precedence | Operator | Type | Description |
| :---: | :---: | :--- | :--- |
| 1 | `+` | Binary | Addition |
| 1 | `-` | Binary | Subtraction |
| 2 | `*` | Binary | Multiplication |
| 2 | `/` | Binary | Division |
| 3 | `^` | Binary | Power (`pow`) |
| 4 | `%` | Binary | Modulo |
| 5 | `$` | Binary | Maximum (`max(X, Y)`) |
| 5 | `&` | Binary | Minimum (`min(X, Y)`) |
| 5 | `@` | Binary | Average (`(X + Y) / 2`) |
| 6 | `~` | Left Unary | Negation (Tilde) |
| 6 | `!` | Right Unary | Factorial (non-negative integers only) |

*(Note: Parentheses `(` `)` isolate sub-expressions and are evaluated prior to outer operations.)*

## Project Structure

```text
.
├── exceptions.py               # Custom exception classes for syntax and math errors
├── parser.py                   # Tokenizes input strings and strips whitespace/tabs
├── validate.py                 # Validates characters, bracket balance, and operator placement
├── tryCalc.py                  # Interactive CLI entry point
├── operators/
│   ├── binary_operators.py     # Implementations for binary arithmetic and custom operators
│   ├── unary_operators.py      # Implementations for unary minus, tilde, and factorial
│   └── precedence.py           # Operator precedence table and registration logic
└── tests/                      # Automated pytest suite
```

## Getting Started

### Prerequisites

- Python 3.14+
- `pytest` (for running the test suite)

### Running the Calculator

Start the interactive prompt from the project root:

```bash
python calculatorMain.py
```

Enter an expression at the prompt:

```text
Enter Expression: 2 + --(3 + 4) * 2 ^ 2 - 6 / 3
28.0
```

### Running Tests

Install `pytest` if it is not already installed:

```bash
pip install pytest
```

Run the test suite:

```bash
pytest
```

## Example Expressions

| Expression | Result | Notes |
| :--- | :--- | :--- |
| `2+5*3` | `17` | Multiplication before addition |
| `2^3^2` | `64` | Left-to-right evaluation for equal precedence |
| `-2^2` | `-4` | Power evaluates before unary minus |
| `--2^2` | `4` | Double unary minus at expression start |
| `2+-2^2` | `6` | Sign minus binds to `2` before exponentiation |
| `2*-(3+4)` | `-14` | Sign minus applied to parenthesized sub-expression |
| `~-3!` | `6` | Equal precedence (6) evaluated left-to-right: `(~(-3))!` |
| `~--3!` | `Error` | Negative factorial is undefined |
| `2++2` | `Error` | Unary `+` is not supported |