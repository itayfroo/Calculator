from exceptions import InvalidExpressionException
from operators.precedence import OperatorPrecedence
from validate import Validate


class Parser:
    @staticmethod
    def _parse_expression_spaces_tabs(expression: str) -> str:
        """
        :param expression: string input expression
        :return: expression parsed from spaces and tabs
        """
        expression = expression.replace(" ", "")
        expression = expression.replace("\t", "")
        return expression

    @staticmethod
    def _parsed_expression_list(expression: str) -> list:
        parsed_expression = Parser._parse_expression_spaces_tabs(expression)
        expression_list = []
        operand = ""

        operators_dict = OperatorPrecedence().get_operators_precedence().keys()

        for x in parsed_expression:
            if not Validate.check_char_validation(x, operators_dict):
                raise InvalidExpressionException(f"Invalid character: {x}")

            if x in "0123456789.":
                operand += x
            else:
                if operand:
                    expression_list.append(operand)
                    operand = ""

                expression_list.append(x)

        if operand:
            expression_list.append(operand)

        return expression_list

    @staticmethod
    def get_parsed_expression(expression: str) -> list:
        parsed_expression = Parser._parsed_expression_list(expression)
        validation = Validate(parsed_expression)
        validation.validate_expression()
        return parsed_expression
