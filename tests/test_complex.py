import pytest

from parser import Parser
from calculator import Calculator


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2 + --(3+4) * 2^2 - 6/3", 28),
        ("((2+3)*4) - (6/2) + 5^2", 42),
        ("10 + 2*(3+4) - (8%3)^2", 20),
        ("2 + (-2)^2 * (3+1) + 0", 18),
        ("(3! + 2^3) * (7%4 + 2)", 70),
        ("(8/4 + 3!) * (2^3 - 5)", 24),
        ("((7$3) + (4&2)) * (6@2)", 36),
        ("(5! / 10) + (2^3 * 4)", 44),
        ("((2+3)^2 - 4!) * (8/2)", 4),
        ("(~-3! + 2^2) * (7 - 4)", 30),
        ("(2^3^2 + 4!) / (5 + 6)", 8),
        ("(2*-3 + 4!) * (8%3 + 1)", 54),
        ("(7$3 + 4&2) * (8@4 + 1)", 63),
        ("((3+2)! / 10) - (2^3-1)", 5),
        ("(-2^2 + 3!) * (5 + 2^2)", 18),
        ("(2--3 + 4!) / (3 + 2^2)", 29 / 7),
        ("((8%3)^2 + 3!) * (4-2)", 20),
        ("(2^(-3) + 7/8) * (3!+2)", 8),
        ("((2@4) + (3$5)) * (9&4)", 32),
        ("(2*-(3+4) + 5!) / (2+3)", 21.2),
    ],
)
def test_complex_expressions(expression, expected):
    assert len(expression) >= 20

    result = Calculator.evaluateInfix(Parser.get_parsed_expression(expression))

    assert result == pytest.approx(expected)
