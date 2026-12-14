class InvalidExpressionException(Exception):
    def __init__(self, message: str = ""):
        self.__message = f"InvalidExpressionException: {message}"
        super().__init__(self.__message)

    def get_message(self):
        return self.__message


class BracketsException(InvalidExpressionException):
    def __init__(self, message: str = ""):
        super().__init__(f"BracketsException: {message}")


class ExitCalculatorException(KeyboardInterrupt):
    def __init__(self):
        super().__init__("ExitCalculatorException: calculator was ended by terminal!")


class MathErrorException(InvalidExpressionException):
    def __init__(self, message: str = ""):
        super().__init__(f"MathErrorException: {message}")


class FactorialException(MathErrorException):
    def __init__(self, message: str = ""):
        super().__init__(f"FactorialException: {message}")


class HashtagException(MathErrorException):
    def __init__(self, message: str = ""):
        super().__init__(f"HashtagException: {message}")
