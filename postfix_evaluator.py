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