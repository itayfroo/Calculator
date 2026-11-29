from exceptions import InvalidExpressionException
from operators.precedence import OperatorPrecedence
from operators.binary_operators import BinaryOperators as bin
from operators.unary_operators import UnaryOperators as un


class Calculator:
    precedences = OperatorPrecedence()
    precedences = precedences.get_operators_precedence()
    @staticmethod
    def precedence(c:str):
        return Calculator.precedences.get(c,-1)

    @staticmethod
    def _applyBinaryOperation(a, b, op):
        """
        :param a: float value
        :param b: float value
        :param op: binary operator
        :return: result of (a op b)
        """
        match op:
            case '+': return bin.addition(a , b)
            case '-': return bin.substruction(a , b)
            case '*': return bin.multiplication(a, b)
            case '/': return bin.devision(a,b)
            case '^': return bin.power(a,b)
            case '@': return bin.average(a,b)
            case '$': return bin.maximum(a,b)
            case '%': return bin.modulu(a,b)
            case '&': return bin.minimum(a,b)
        return 0


    @staticmethod
    def _applyUnaryOperation(val: float,op:str) -> float:
        """
        :param val: float value
        :param op: unary operator
        :return: unary operator of value
        """
        match op:
            case '!': return un.factorial(val)
            case '~': return un.tilda(val)
            case 'unary-': return un.unary_minus(val)
        return 0.0


    @staticmethod
    def isRightAssociative(op:str):
        """
        :param op: operator
        :return: True if op is right associative, else False
        """
        return op == '^'


    @staticmethod
    def isNumber(token: str) -> bool:
        """
        :param token: string value
        :return: True if token is a number, else False
        """
        if not token:
            return False
        start = 1 if token[0] == '-' else 0
        if start == 1 and len(token) == 1:
            return False
        for ch in token[start:]:
            if not (ch.isdigit() or ch =='.'):
                return False
        return True

    @staticmethod
    def _make_list_strList(expression:list) ->list[str]:
        """
        :param expression: list of operands and operators
        :return: expression list where each item is converted to string
        """
        for i in range(len(expression)):
            expression[i] = str(expression[i])
        return expression

    @staticmethod
    def is_right_unary_operator(op:str) -> bool:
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
    def _is_unary_minus(token:str,arr:list,i: int) -> bool:
        """

        :param oper:
        :return:
        """
        return token == "-" and (i == 0 or arr[i - 1] == "(" or
                (not Calculator.isNumber(arr[i - 1])and arr[i - 1] != ")"
                 and not Calculator.is_right_unary_operator(arr[i - 1])))


    @staticmethod
    def evaluateInfix(arr):
        try:
            values = []
            ops = []
            arr = Calculator._make_list_strList(arr)
            n = len(arr)

            for i in range(n):
                token = arr[i]

                if Calculator._is_unary_minus(token,arr,i):
                    token = "unary-"

                if Calculator.isNumber(token):
                    values.append(float(token))

                elif token == "(":
                    ops.append(token)

                elif token == ')':
                    while ops[-1] != '(':
                        op = ops.pop()
                        if Calculator.is_left_unary_operator(op):
                            val = values.pop()
                            values.append(Calculator._applyUnaryOperation(val, op))
                        else:
                            val2 = values.pop()
                            val1 = values.pop()
                            values.append(Calculator._applyBinaryOperation(val1, val2, op))

                    ops.pop()
                    continue

                elif Calculator.is_left_unary_operator(token):
                    ops.append(token)

                else:
                    while (ops and ops[-1] != '(' and (Calculator.precedence(ops[-1]) > Calculator.precedence(token)
                    or (Calculator.precedence(ops[-1]) == Calculator.precedence(token)and not Calculator.isRightAssociative(token)))):
                        op = ops.pop()
                        if Calculator.is_left_unary_operator(op):
                            val = values.pop()
                            values.append(Calculator._applyUnaryOperation(val, op))
                        else:
                            val2 = values.pop()
                            val1 = values.pop()
                            values.append(Calculator._applyBinaryOperation(val1, val2, op))

                    if Calculator.is_right_unary_operator(token):
                        val = values.pop()
                        values.append(Calculator._applyUnaryOperation(val, token))
                    else:
                        ops.append(token)

            # Process remaining operators
            while ops:
                op = ops.pop()

                if Calculator.is_left_unary_operator(op):
                    val = values.pop()
                    values.append(Calculator._applyUnaryOperation(val, op))
                else:
                    val2 = values.pop()
                    val1 = values.pop()
                    values.append(Calculator._applyBinaryOperation(val1, val2, op))

            if len(values) != 1:
                raise InvalidExpressionException("Invalid expression")

            return values[0]

        except Exception as e:
            raise InvalidExpressionException(e.__str__())


