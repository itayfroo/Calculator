class InvalidExpressionException(Exception):

    def __init__(self,message:str=""):
        self.__message = f"InvalidExpressionException: {message}"
        super().__init__(self.__message)



    def get_message(self):
        return self.__message


class FactorialException(InvalidExpressionException):
    def __init__(self,message:str =""):
        super().__init__(f"FactorialException: {message}")



class BracketsException(InvalidExpressionException):
    def __init__(self,message:str =""):
        super().__init__(f"BracketsException: {message}")

class ExitCalculatorException(KeyboardInterrupt):
    def __init__(self):
        super().__init__("ExitCalculatorException: calculator was ended by terminal!")

class MathErrorException(ValueError):
    def __init__(self,message:str=""):
        super().__init__(message)
        self.__message = f"MathErrorException: {message}"

    def get_message(self):
        return self.__message