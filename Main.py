"""Demonstrate the infix converter and postfix evaluator working together."""

from infix_converter import InfixToPostfixConverter
from postfix_evaluator import PostfixEvaluator

def demo_evaluator(evaluator):
    print("----- Postfix Evaluator -----")
    good = ["5 3 +", "8 2 - 3 +", "5 3 8 * + 2 /", "35 27 + 3 *"]
    bad = ["5 +", "2 3 4 +", "8 0 /", "3 4 &", "3 + 4"]
    for expression in good + bad:
        try:
            print(f"[{expression}] = {evaluator.evaluate(expression)}")
        except (ValueError, ZeroDivisionError) as error:
            print(f"[{expression}] -> ERROR: {error}")


def demo_converter(converter):
    print("\n----- Infix to Postfix Converter -----")
    good = ["A + B", "A + B * C", "( A + B ) * C", "( A + B * ( C - D ) ) / E"]
    bad = ["A + * B", "A B + C", "( A + B", "A + B )", "A + B ; C", ""]
    for expression in good + bad:
        try:
            print(f"[{expression}] -> [{converter.convert(expression)}]")
        except ValueError as error:
            print(f"[{expression}] -> ERROR: {error}")


def demo_integration(converter, evaluator):
    print("\n----- Integration: convert, then evaluate -----")
    for infix in ["( 5 + 3 ) * 8", "8 - 2 + 3", "20 / ( 2 + 3 ) * 4", "5 + * 3"]:
        try:
            postfix = converter.convert(infix)
            print(f"[{infix}] -> [{postfix}] = {evaluator.evaluate(postfix)}")
        except (ValueError, ZeroDivisionError) as error:
            print(f"[{infix}] -> ERROR: {error}")


def main():
    converter = InfixToPostfixConverter()
    evaluator = PostfixEvaluator()
    demo_evaluator(evaluator)
    demo_converter(converter)
    demo_integration(converter, evaluator)


if __name__ == "__main__":
    main()

