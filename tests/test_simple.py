import pytest

from parser import Parser
from calculator import Calculator


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("5+3", 8),
        ("5-3", 2),
        ("5*3", 15),
        ("5/2", 2.5),
        ("2^3", 8),
        ("7%3", 1),
        ("7$3", 7),
        ("7&3", 3),
        ("5@2", 3.5),
        ("~3", -3),
        ("5!", 120),
        ("-2^2", -4),
        ("2+-2^2", 6),
        ("2--3", 5),
        ("2+5*3", 17),
    ],
)
def test_simple_expressions(expression, expected):
    result = Calculator.evaluateInfix(Parser.get_parsed_expression(expression))

    assert result == pytest.approx(expected)
