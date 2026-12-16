"""Evaluate postfix (Reverse Polish) arithmetic expressions with a Stack."""

import re

from stack import Stack

_NUMBER = re.compile(r"^\d+(\.\d+)?$")


class PostfixEvaluator:
    """Evaluate space-separated postfix expressions using +, -, *, /."""

    OPERATORS = {"+", "-", "*", "/"}

    def evaluate(self, expression):
        """Return the numeric value of a postfix expression.

        Args:
            expression: Tokens separated by spaces, e.g. "5 3 8 * +".

        Returns:
            An int or float. Division always produces a float.

        Raises:
            ValueError: Empty expression, invalid token, too few operands
                for an operator, or too many operands left over.
            ZeroDivisionError: Division by zero.
        """
        tokens = expression.split()
        if not tokens:
            raise ValueError("empty expression")

        operands = Stack()
        for token in tokens:
            if _NUMBER.match(token):
                operands.push(float(token) if "." in token else int(token))
            elif token in self.OPERATORS:
                # Check first so pop() can never underflow.
                if operands.size() < 2:
                    raise ValueError(f"insufficient operands for '{token}'")
                right = operands.pop()  # right operand comes off first
                left = operands.pop()
                operands.push(self._apply(left, token, right))
            else:
                raise ValueError(f"invalid token '{token}'")

        if operands.size() != 1:
            raise ValueError("too many operands")
        return operands.pop()

    @staticmethod
    def _apply(left, operator, right):
        """Return left <operator> right, rejecting division by zero."""
        if operator == "+":
            return left + right
        if operator == "-":
            return left - right
        if operator == "*":
            return left * right
        if right == 0:
            raise ZeroDivisionError("division by zero")
        return left / right


def _run_tests():
    """Check valid and invalid postfix expressions."""
    evaluator = PostfixEvaluator()

    valid = [
        ("5 3 +", 8),
        ("8 2 - 3 +", 9),
        ("5 3 8 * +", 29),
        ("6 2 / 3 +", 6.0),
        ("5 8 + 3 -", 10),
        ("5 3 + 8 *", 64),
        ("8 2 3 * + 6 -", 8),
        ("5 3 8 * + 2 /", 14.5),
        ("8 2 + 3 6 * -", -8),
        ("5 3 + 8 2 / -", 4.0),
        ("35 27 + 3 *", 186),
        ("23 30 15 * /", 23 / (30 * 15)),
    ]
    for expression, expected in valid:
        result = evaluator.evaluate(expression)
        assert result == expected, f"{expression}: got {result}, expected {expected}"
        print(f"  [{expression}] = {result}")

    invalid = [
        ("26 28 + 32 2 ; - 5 /", ValueError),
        ("2 3 4 +", ValueError),
        ("20 29 9 * ;", ValueError),
        ("25 23 - +", ValueError),
        ("8 0 /", ZeroDivisionError),
        ("5 +", ValueError),
        ("3 + 4", ValueError),
        ("", ValueError),
    ]
    for expression, error_type in invalid:
        try:
            evaluator.evaluate(expression)
        except error_type as error:
            print(f"  [{expression}] -> {error_type.__name__}: {error}")
        else:
            raise AssertionError(f"[{expression}] should raise {error_type.__name__}")

    print("All postfix evaluator tests passed.")


if __name__ == "__main__":
    _run_tests()
