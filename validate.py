from calculator import Calculator
from exceptions import BracketsException, InvalidExpressionException
from operators.binary_operators import BinaryOperators
from operators.precedence import OperatorPrecedence
from operators.unary_operators import UnaryOperators


class Validate:
    def __init__(self, expression: list):
        self._expression = expression

    @staticmethod
    def check_char_validation(token: str, operators) -> bool:
        """
        :param token: char
        :param operators: all operators
        :return: True if char is a digit or an operator, else False
        """
        return token in "0123456789." or token in operators

    @staticmethod
    def _not_legal_before_binary(token: str, i: int):
        """

        :param token: self._expression[i-1]
        :param i: index
        :return: True if the token is not legal before a binary operator, else False
        """
        return (
            token != ")"
            and not Calculator.isNumber(token)
            and not Calculator.is_right_unary_operator(token)
            or i == 0
        )

    def _check_before_closer(self):
        """
        :return: True if before every ) there is a valid token else raises InvalidExpressionException
        """
        for i in range(len(self._expression)):
            try:
                if self._expression[i] == ")":
                    if not (
                        Calculator.isNumber(str(self._expression[i - 1]))
                        or self._expression[i - 1] == ")"
                        or str(self._expression[i - 1])
                        in UnaryOperators.operators["right"]
                    ):
                        raise InvalidExpressionException(
                            "before ')' can come only operand or left unary operator"
                        )
            except:
                raise InvalidExpressionException("')' problem")
        return True

    def _check_binary_operators(self) -> bool:
        """
        :return: True if every binary operand is between 2 operands, else raise InvalidExpressionException
        """
        operators = BinaryOperators.operators
        for i in range(len(self._expression)):
            token = self._expression[i]
            if token == "-":
                continue
            if token in operators:
                try:
                    if Validate._not_legal_before_binary(
                        str(self._expression[i - 1]), i
                    ):
                        raise InvalidExpressionException(
                            f"Binary operator '{token}' has to come after an operand, "
                            f"got {self._expression[i - 1]} instead!"
                        )
                    elif not (
                        self._expression[i + 1] in ("(", "-", "~")
                        or Calculator.isNumber(str(self._expression[i + 1]))
                    ):
                        raise InvalidExpressionException(
                            f"Binary operator '{token}' has to come before an operand, "
                            f"got {self._expression[i + 1]} instead!"
                        )
                except:
                    raise InvalidExpressionException(
                        f"Not every binary operator is between 2 operands: '{token}'"
                    )
        return True

    def _check_tildes(self):
        """
        :return: True if every tilde is single,
        else raise InvalidExpressionException.
        """
        tilde = False
        for token in self._expression:
            if token == "~":
                if tilde:
                    raise InvalidExpressionException("~ operator has to be single!")
                tilde = True

            elif Calculator.isNumber(str(token)):
                tilde = False
        return True

    def _check_brackets_validation(self) -> bool:
        """
        :param expression: list of operators and operands
        :return: True if for every '(' there is a ')' else False
        """
        brackets = []
        last = ""
        for char in self._expression:
            if char == "(":
                if (
                    last != ""
                    and last
                    not in OperatorPrecedence().get_operators_precedence().keys()
                ):
                    raise BracketsException("'(' came after no operator!")
                brackets.append(char)

            elif char == ")":
                if len(brackets) == 0:
                    raise BracketsException("')' came before a '(' !")
                elif last == "(":
                    raise BracketsException("Empty brackets '()'!")
                brackets.pop()
            last = char
        if len(brackets) == 0:
            return True
        else:
            raise BracketsException("Not every '(' has a ')'!")

    def _check_right_unary_operators(self):
        """
        :return: True if every right unary operators
        """
        operators = UnaryOperators.operators["right"]
        for i in range(len(self._expression)):
            if self._expression[i] in operators:
                if i == 0:
                    raise InvalidExpressionException(
                        f"'{self._expression[i]}' cant be first in expression!"
                    )
                if self._expression[
                    i - 1
                ] != ")" and not Calculator.is_right_unary_operator(
                    self._expression[i - 1]
                ):
                    try:
                        float(self._expression[i - 1])
                    except:
                        raise InvalidExpressionException(
                            "Right unary operand has to come after a number!"
                        )
        return True

    def _check_left_unary_operator(self):
        arr = self._expression

        for i, token in enumerate(arr):
            if token != "~":
                continue

            if i > 0:
                previous = arr[i - 1]

                if (
                        Calculator.isNumber(str(previous))
                        or previous == ")"
                        or Calculator.is_right_unary_operator(previous)
                ):
                    raise InvalidExpressionException(
                        "Invalid tilde position!"
                    )

                if previous == "-":
                    if i < 2 or not (
                            Calculator.isNumber(str(arr[i - 2]))
                            or arr[i - 2] == ")"
                            or Calculator.is_right_unary_operator(arr[i - 2])
                    ):
                        raise InvalidExpressionException(
                            "Tilde cannot follow a prefix minus!"
                        )

            j = i + 1

            while j < len(arr) and arr[j] == "-":
                j += 1

            if j == len(arr) or not Calculator.isNumber(str(arr[j])):
                raise InvalidExpressionException(
                    "Tilde requires a number!"
                )

        return True

    def _check_token_order(self) -> bool:
        expecting_operand = True

        for token in self._expression:
            if Calculator.isNumber(str(token)):
                if not expecting_operand:
                    raise InvalidExpressionException("Missing operator!")
                expecting_operand = False

            elif token == "(":
                if not expecting_operand:
                    raise InvalidExpressionException("Invalid '(' position!")

            elif token == ")":
                if expecting_operand:
                    raise InvalidExpressionException("Invalid ')' position!")

            elif Calculator.is_right_unary_operator(token):
                if expecting_operand:
                    raise InvalidExpressionException("Missing operand!")

            elif token in ("-", "~") and expecting_operand:
                continue

            elif token in BinaryOperators.operators:
                if expecting_operand:
                    raise InvalidExpressionException("Missing operand!")
                expecting_operand = True

            else:
                raise InvalidExpressionException(f"Invalid token: {token}")

        if expecting_operand:
            raise InvalidExpressionException("Missing operand!")

        return True

    def validate_expression(self):
        return (
                self._check_token_order()
                and self._check_brackets_validation()
                and self._check_right_unary_operators()
                and self._check_binary_operators()
                and self._check_tildes()
                and self._check_before_closer()
                and self._check_left_unary_operator()
        )
