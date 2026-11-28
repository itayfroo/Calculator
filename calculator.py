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
    def applyOperation(a, b, op):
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
    def isRightAssociative(op):
        return op == '^'

    @staticmethod
    def isNumber(token: str) -> bool:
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
        for i in range(len(expression)):
            expression[i] = str(expression[i])
        return expression

    @staticmethod
    def evaluateInfix(arr):
        values = []
        ops = []
        arr = Calculator._make_list_strList(arr)
        print(arr)
        n = len(arr)
        for i in range(n):
            token = arr[i]

            # If it's a number, push to values stack
            if Calculator.isNumber(token):
                values.append(float(token))
            elif token == "(":
                ops.append('(')

            elif token == ')':
                while ops[-1]!='(':
                    val2 = values.pop()
                    val1 = values.pop()
                    op = ops.pop()
                    values.append(Calculator.applyOperation(val1, val2, op))
                ops.pop()
            else:
                while (ops and (Calculator.precedence(ops[-1]) >= Calculator.precedence(token))
                       and not Calculator.isRightAssociative(token)) and ops[-1]!='(':
                    val2 = values.pop()
                    val1 = values.pop()
                    op = ops.pop()
                    values.append(Calculator.applyOperation(val1, val2, op))
                ops.append(token)

        # Process remaining operators
        while ops:
            val2 = values.pop()
            val1 = values.pop()
            op = ops.pop()
            values.append(Calculator.applyOperation(val1, val2, op))

        return values[0]



