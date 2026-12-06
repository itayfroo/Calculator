import pytest

from parser import Parser
from calculator import Calculator
from exceptions import InvalidExpressionException


@pytest.mark.parametrize("expression", [
    "2*^3",
    "abcdef",
    "",
    " \t \t ",
    "2-+3"
])
def test_invalid_expressions(expression):
    with pytest.raises(InvalidExpressionException):
        Calculator.evaluateInfix(
            Parser.get_parsed_expression(expression)
        )