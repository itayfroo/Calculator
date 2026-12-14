from calculator import Calculator
from exceptions import ExitCalculatorException, InvalidExpressionException
from parser import Parser


def run_calculator():
    while True:
        try:
            expression = Parser.get_parsed_expression(input("Enter Expression: "))
            print(Calculator.evaluateInfix(expression))
        except InvalidExpressionException as e:
            print(e)


def main():
    try:
        run_calculator()
    except KeyboardInterrupt:
        print()
        print(ExitCalculatorException())


if __name__ == "__main__":
    main()
