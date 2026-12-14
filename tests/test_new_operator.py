import pytest

from parser import Parser
from calculator import Calculator
from exceptions import InvalidExpressionException, MathErrorException, HashtagException


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("(12345# + 9876#) * (456# - 111#)", 540),

        ("(999## + 888##) * (123# + 400#)", 150),

        ("(2^12# + 3^21#) * (1001# + 999#)", 1015),

        ("((345+678)# + (1234*2)#) * (9999## + 101#)", 286),

        ("(123# * 456# + 789#)# + (9009# * 101#)#", 15),

        ("(98765# - 12345#) * (10000# + (999-111)#)", 500),

        ("(((123#)!)# + (5!)#) * (999# - 111#)", 288),
    ],
)
def test_valid_digit_sum(expression, expected):
    result = Calculator.evaluateInfix(
        Parser.get_parsed_expression(expression)
    )

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "expression",
    [
        "(123# + 456#) * (-789)#",
        "((123# - 456#) * 2)# + 999##",
        "(100# + 200# - 999##)# * (456# + 789#)",
    ],
)
def test_invalid_digit_sum(expression):
    with pytest.raises(HashtagException):
        Calculator.evaluateInfix(
            Parser.get_parsed_expression(expression)
        )