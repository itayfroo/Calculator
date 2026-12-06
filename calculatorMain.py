from parser import Parser
from calculator import Calculator
from exceptions import InvalidExpressionException

while True:
    try:
        expression = Parser.get_parsed_expression(input("Enter Expression: "))
        print(Calculator.evaluateInfix(expression))
    except InvalidExpressionException as e:
        print(e.get_message())