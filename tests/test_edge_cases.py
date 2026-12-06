import pytest

from parser import Parser
from calculator import Calculator
from exceptions import InvalidExpressionException


@pytest.mark.parametrize(
    "expression, expected",
    [
        # Equal precedence
        ("2^3^2", 64),
        ("8/4*2", 4),
        ("10-3+2", 9),
        ("8@4@2", 4),
        # Unary minus
        ("-2^2", -4),
        ("--2^2", 4),
        ("---2^2", -4),
        ("-3!", -6),
        ("--3!", 6),
        # Sign minus
        ("2--3", 5),
        ("2---3", -1),
        ("2----3", 5),
        ("2^-3", 0.125),
        ("2*-3", -6),
        ("2*-(3+4)", -14),
        ("2--(3+4)", 9),
        # Tilde
        ("~-3", 3),
        ("~--3", -3),
        ("~-3!", 6),
        ("3+~-3", 6),
        # Factorial
        ("0!", 1),
        ("1!", 1),
        ("3!!", 720),
        ("(6/2)!", 6),
        # Nested parentheses
        ("((((2))))", 2),
        ("-(-2^2)", 4),
        ("2*(-3)^2", 18),
        ("-(2+3)^2", -25),
        # Whitespace
        (" 2 + 3 ", 5),
        ("\t2+\t3", 5),
        # Zero
        ("0+0", 0),
        ("0*5", 0),
        ("0/5", 0),
        ("5^0", 1),
    ],
)
def test_valid_edge_cases(expression, expected):
    result = Calculator.evaluateInfix(Parser.get_parsed_expression(expression))

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "expression",
    [
        # Invalid minus combinations
        "-",
        "--",
        "2-",
        "2+-",
        "2*-",
        "+2",
        "2++2",
        "2-+2",
        "-~3",
        "--~--3",
        # Invalid tilde combinations
        "~~3",
        "~-~3",
        "3~",
        "3~2",
        "~",
        "2--~3",
        # Invalid factorial
        "!3",
        "2--3!",
        "~--3!",
        "(-3)!",
        "(5/2)!",
        "3!2",
        # Invalid parentheses
        "()",
        "(2",
        "2)",
        "((2)",
        "2(3)",
        "(2)3",
        "(2)(3)",
        "2+(3+)4",
        "2+(3-)4",
        "2+[3]",
        "2+{3}",
        # Mathematical errors
        "2/0",
        "2%0",
        "0^-1",
        "(-2)^(1/2)",
        # Invalid characters
        "2+abc",
        "2+?",
        "2+²",
        "2+①",
        # Integer-only input
        "2.5",
        "3.14+2",
    ],
)
def test_invalid_edge_cases(expression):
    with pytest.raises(InvalidExpressionException):
        Calculator.evaluateInfix(Parser.get_parsed_expression(expression))
