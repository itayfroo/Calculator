from exceptions import MathErrorException


class BinaryOperators:
    operators = ["+", "-", "*", "/", "^", "%", "$", "@", "&"]

    @staticmethod
    def addition(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: oper1+oper2
        """
        return oper1 + oper2

    @staticmethod
    def substruction(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: oper1-oper2
        """
        return oper1 - oper2

    @staticmethod
    def multiplication(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: oper1*oper2
        """
        return oper1 * oper2

    @staticmethod
    def devision(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: oper1/oper2(if oper2==0 return DevisionByZeroException)
        """
        result = 0
        try:
            result = oper1 / oper2
            return result
        except ArithmeticError:
            raise MathErrorException("Can't devide by zero!")

    @staticmethod
    def power(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: oper1^oper2
        """
        if isinstance(oper1, int) and isinstance(oper2, int) and abs(oper1) > 1 and oper2 > 0:
            if (abs(oper1).bit_length() - 1) * oper2 >= 14000:
                raise MathErrorException("Power exceeds supported range!")
        if oper1==0 and oper2 == 0:
            raise MathErrorException("undefined 0^0!")
        result = pow(oper1, oper2)
        if isinstance(result, int) and result.bit_length() > 14000:
            raise MathErrorException("Power exceeds supported range!")
        return result

    @staticmethod
    def modulu(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: oper1 % oper2(if oper2==0 return DevisionByZeroException)
        """
        result = 0
        try:
            result = oper1 % oper2
            return result
        except ArithmeticError:
            raise ArithmeticError("Can't modulu by zero!")

    @staticmethod
    def maximum(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: max(oper1,oper2)
        """
        return max(oper2, oper1)

    @staticmethod
    def minimum(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: min(oper1,oper2)
        """
        return min(oper1, oper2)

    @staticmethod
    def average(oper1: float, oper2: float) -> float:
        """
        :param oper1: float
        :param oper2: float
        :return: average(oper1,oper2)
        """
        return BinaryOperators.devision(BinaryOperators.addition(oper1, oper2), 2)
