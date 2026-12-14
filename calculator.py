from exceptions import InvalidExpressionException, MathErrorException
from operators.binary_operators import BinaryOperators as bin
from operators.precedence import OperatorPrecedence
from operators.unary_operators import UnaryOperators as un


class Calculator:
    precedences = OperatorPrecedence()
    precedences = precedences.get_operators_precedence()

    @staticmethod
    def _is_real_number(num: float) -> bool:
        return not isinstance(num, complex)

    @staticmethod
    def precedence(c: str):
        return Calculator.precedences.get(c, -1)

    @staticmethod
    def _applyBinaryOperation(a, b, op):
        """
        :param a: float value
        :param b: float value
        :param op: binary operator
        :return: result of (a op b)
        """
        match op:
            case "+":
                return bin.addition(a, b)
            case "-":
                return bin.substruction(a, b)
            case "*":
                return bin.multiplication(a, b)
            case "/":
                return bin.devision(a, b)
            case "^":
                return bin.power(a, b)
            case "@":
                return bin.average(a, b)
            case "$":
                return bin.maximum(a, b)
            case "%":
                return bin.modulu(a, b)
            case "&":
                return bin.minimum(a, b)
        return 0

    @staticmethod
    def _push_result(values, result):
        Calculator.check_answer(result)
        values.append(result)

    @staticmethod
    def _applyUnaryOperation(val: float, op: str):
        match op:
            case "!":
                return un.factorial(val)
            case "~":
                return un.tilda(val)
            case "unary-" | "sign-":
                return un.unary_minus(val)
            case "#":
                return un.hashtag(val)
        raise InvalidExpressionException(f"Unknown binary operator: {op}")

    @staticmethod
    def isNumber(token: str) -> bool:
        if not token:
            return False

        if token[0] == "-":
            token = token[1:]

        if not token or token.count(".") > 1:
            return False

        digits = token.replace(".", "")

        return bool(digits) and all(ch in "0123456789" for ch in digits)

    @staticmethod
    def _make_list_strList(expression: list) -> list[str]:
        """
        :param expression: list of operands and operators
        :return: expression list where each item is converted to string
        """
        for i in range(len(expression)):
            expression[i] = str(expression[i])
        return expression

    @staticmethod
    def is_right_unary_operator(op: str) -> bool:
        """
        :param op: string operator
        :return: True if op is right unary operator
        """
        operators = un.operators["right"]
        return op in operators

    @staticmethod
    def is_left_unary_operator(op: str) -> bool:
        """
        :param op: string operator
        :return: True if op is left unary operator
        """
        operators = un.operators["left"]
        return op in operators

    @staticmethod
    def _classify_minus(arr: list, i: int) -> str:
        """
        :param arr: expression
        :param i: index
        :return: type of '-'
        """
        if i == 0:
            return "unary-"
        previous = arr[i - 1]
        if previous in ("(", "unary-"):
            return "unary-"
        if (
            Calculator.isNumber(previous)
            or previous == ")"
            or Calculator.is_right_unary_operator(previous)
        ):
            return "-"
        return "sign-"

    @staticmethod
    def check_answer(answer) -> bool:
        """
        :param answer: float answer
        :return: True if the answer is valid else raise MathErrorException
        """
        if isinstance(answer, complex):
            raise MathErrorException("Complex number!")
        if answer != answer:
            raise MathErrorException("Undefined mathematical result!")
        if answer in (float("inf"), float("-inf")):
            raise MathErrorException("Number exceeds supported range!")
        return True

    @staticmethod
    def evaluateInfix(arr):
        try:
            values = []
            ops = []
            arr = Calculator._make_list_strList(arr)
            n = len(arr)

            for i in range(n):
                token = arr[i]
                if token == "-":
                    token = Calculator._classify_minus(arr, i)
                    arr[i] = token
                if Calculator.isNumber(token):
                    if "." in token:
                        value = float(token)
                    else:
                        value = int(token)

                    Calculator.check_answer(value)
                    values.append(value)

                elif token == "(":
                    ops.append(token)
                elif token == ")":
                    while ops[-1] != "(":
                        op = ops.pop()
                        if Calculator.is_left_unary_operator(op):
                            val = values.pop()
                            values.append(Calculator._applyUnaryOperation(val, op))
                        else:
                            val2 = values.pop()
                            val1 = values.pop()
                            values.append(
                                Calculator._applyBinaryOperation(val1, val2, op)
                            )
                        Calculator.check_answer(values[-1])

                    ops.pop()
                    continue

                elif Calculator.is_left_unary_operator(token):
                    ops.append(token)
                else:
                    while (
                        ops
                        and ops[-1] != "("
                        and (
                            Calculator.precedence(ops[-1])
                            > Calculator.precedence(token)
                            or (
                                Calculator.precedence(ops[-1])
                                == Calculator.precedence(token)
                            )
                        )
                    ):
                        op = ops.pop()
                        if Calculator.is_left_unary_operator(op):
                            val = values.pop()
                            values.append(Calculator._applyUnaryOperation(val, op))
                        else:
                            val2 = values.pop()
                            val1 = values.pop()
                            values.append(
                                Calculator._applyBinaryOperation(val1, val2, op)
                            )
                        Calculator.check_answer(values[-1])

                    if Calculator.is_right_unary_operator(token):
                        val = values.pop()
                        values.append(Calculator._applyUnaryOperation(val, token))
                        Calculator.check_answer(values[-1])
                    else:
                        ops.append(token)

            while ops:
                op = ops.pop()
                if Calculator.is_left_unary_operator(op):
                    val = values.pop()
                    values.append(Calculator._applyUnaryOperation(val, op))
                else:
                    val2 = values.pop()
                    val1 = values.pop()
                    values.append(Calculator._applyBinaryOperation(val1, val2, op))

                Calculator.check_answer(values[-1])

            if len(values) != 1:
                raise InvalidExpressionException("Invalid expression")
            answer = values[0]
            if Calculator.check_answer(answer):
                return answer

        except InvalidExpressionException:
            raise

        except Exception as e:
            raise InvalidExpressionException(str(e)) from e
