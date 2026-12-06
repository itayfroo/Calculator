from parser import Parser
from calculator import Calculator
from exceptions import InvalidExpressionException, ExitCalculatorException

def run_calculator():
    while True:
        try:
            expression = Parser.get_parsed_expression(input("Enter Expression: "))
            print(Calculator.evaluateInfix(expression))
        except InvalidExpressionException as e:
            print(e.get_message())

def main():
    try:
        run_calculator()
    except KeyboardInterrupt as e:
        print()
        print(ExitCalculatorException())

if __name__ == "__main__":
    main()