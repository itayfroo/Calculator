from exceptions import FactorialException, HashtagException
from operators.binary_operators import BinaryOperators


class UnaryOperators:
    operators = {"left": ["~", "unary-", "sign-"], "right": ["!", "#"]}

    @staticmethod
    def tilda(oper: float) -> float:
        """
        :param oper: float
        :return: -oper
        """
        return BinaryOperators.multiplication(oper, -1)

    @staticmethod
    def factorial(oper: float) -> int:
        if oper < 0:
            raise FactorialException("Factorial cannot receive a negative number.")
        if oper % 1 != 0:
            raise FactorialException("Factorial requires an integer.")
        if oper > 1500:
            raise FactorialException("Factorial exceeds supported range!")
        answer = 1
        for i in range(2, int(oper) + 1):
            answer *= i
        return answer

    @staticmethod
    def unary_minus(oper: float) -> float:
        return UnaryOperators.tilda(oper)

    @staticmethod
    def hashtag(oper: float) -> float:
        if oper < 0:
            raise HashtagException("Cannot apply # on negative number!")
        elif oper % 1 != 0:
            raise HashtagException(
                f"# operator requires an integer: got {oper} instead!"
            )
        try:
            res = 0
            while oper != 0:
                res += oper % 10
                oper //= 10
            return res
        except:
            raise HashtagException("# operator error!")
