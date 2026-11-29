from exceptions import FactorialException
from operators.binary_operators import BinaryOperators
class UnaryOperators:

    operators = {"left":["~","unary-"],"right":["!"]}
    @staticmethod
    def tilda(oper:float) -> float:
        """
        :param oper: float
        :return: -oper
        """
        return BinaryOperators.multiplication(oper,-1)

    @staticmethod
    def factorial(oper: float) -> float:
        """
        :param oper: float
        :return: oper!(if oper<0 return NegativeFactorialException)
        """
        if 0<=oper<2:
            return 1
        if oper<0:
            raise FactorialException("Cant take negative factorial!")
        answer=1
        if float(int(oper)) != oper:
            print(f"Factorial trunction: converted {oper}to int: {int(oper)}")
        for i in range(2,int(oper+1)):
            answer*=i
        return float(answer)

    @staticmethod
    def unary_minus(oper:float) ->float:
        return UnaryOperators.tilda(oper)