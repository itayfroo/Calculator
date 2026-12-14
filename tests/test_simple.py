import pytest

from calculator import Calculator
from parser import Parser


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
        ("2.5+3.7", 6.2),
        ("0.1+0.2", 0.3),
        ("-2.5^2", -6.25),
        ("2*-3.5", -7),
        ("2.5^2", 6.25),
        ("5.5%2", 1.5),
        ("~2.5", -2.5),
        (".5+1.5", 2),
        ("5.+2.5", 7.5),
        ("5.0!", 120),
    ],
)
def test_simple_expressions(expression, expected):
    result = Calculator.evaluateInfix(Parser.get_parsed_expression(expression))

    assert result == pytest.approx(expected)
