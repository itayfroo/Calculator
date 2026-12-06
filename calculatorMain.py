from parser import Parser
from calculator import Calculator
from exceptions import InvalidExpressionException, ExitCalculatorException

def start_calculator():
    try:
        while True:
            try:
                expression = Parser.get_parsed_expression(input("Enter Expression: "))
                print(Calculator.evaluateInfix(expression))
            except InvalidExpressionException as e:
                print(e.get_message())
    except ExitCalculatorException as e:
        print(e)

def main():
    start_calculator()


if __name__ == "__main__":
    main()