"""Convert infix expressions to postfix using the shunting-yard algorithm."""

from stack import Stack


class InfixToPostfixConverter:
    """Convert space-separated infix expressions to postfix notation.

    Operands are alphanumeric tokens (A, B, 12). Operators are + - * /
    (all binary and left-associative). Parentheses are supported.
    """

    PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}

    def convert(self, expression):
        """Return the postfix form of an infix expression.

        Args:
            expression: Tokens separated by spaces, e.g. "( A + B ) * C".

        Returns:
            The postfix expression as a space-separated string.

        Raises:
            ValueError: Empty or incomplete expression, invalid token,
                misplaced operator or operand, or mismatched parentheses.
        """
        tokens = expression.split()
        if not tokens:
            raise ValueError("empty expression")

        output = []
        stack = Stack()  # holds operators and '('
        expect_operand = True  # True when an operand or '(' must come next
        previous = None

        for token in tokens:
            if token.isalnum():
                if not expect_operand:
                    raise ValueError(f"misplaced operand '{token}'")
                output.append(token)
                expect_operand = False
            elif token == "(":
                if not expect_operand:
                    raise ValueError("misplaced '(' (operator expected)")
                stack.push(token)
            elif token == ")":
                if previous == "(":
                    raise ValueError("empty parentheses")
                if expect_operand:
                    raise ValueError("misplaced ')' (operand expected)")
                self._pop_until_open_paren(stack, output)
            elif token in self.PRECEDENCE:
                if expect_operand:
                    raise ValueError(f"misplaced operator '{token}'")
                # Equal precedence pops too, which gives left associativity.
                while (
                    not stack.is_empty()
                    and stack.peek() in self.PRECEDENCE
                    and self.PRECEDENCE[stack.peek()] >= self.PRECEDENCE[token]
                ):
                    output.append(stack.pop())
                stack.push(token)
                expect_operand = True
            else:
                raise ValueError(f"invalid token '{token}'")
            previous = token

        if expect_operand:
            raise ValueError("incomplete expression (operand expected at end)")

        while not stack.is_empty():
            top = stack.pop()
            if top == "(":
                raise ValueError("mismatched parentheses: missing ')'")
            output.append(top)
        return " ".join(output)

    @staticmethod
    def _pop_until_open_paren(stack, output):
        """Move operators to output until '(' is found, then discard it."""
        while not stack.is_empty() and stack.peek() != "(":
            output.append(stack.pop())
        if stack.is_empty():
            raise ValueError("mismatched parentheses: extra ')'")
        stack.pop()  # discard the matching '('

def _run_tests():
    """Check precedence, associativity, parentheses, and error cases."""
    converter = InfixToPostfixConverter()

    valid = [
        ("A + B", "A B +"),
        ("A + B * C", "A B C * +"),
        ("( A + B ) * C", "A B + C *"),
        ("A * B + C / D", "A B * C D / +"),
        ("( A + B ) * ( C - D )", "A B + C D - *"),
        ("A + B * C - D / E", "A B C * + D E / -"),
        ("A * ( B + C ) / D", "A B C + * D /"),
        ("( A + B * C ) / ( D - E )", "A B C * + D E - /"),
        ("A + ( B - C ) * D", "A B C - D * +"),
        ("( A + B * ( C - D ) ) / E", "A B C D - * + E /"),
        ("A - B + C", "A B - C +"),  # left associativity
        ("A / B * C", "A B / C *"),
        ("( ( ( ( ( ( ( ( A + B ) ) ) ) ) ) ) )", "A B +"),
        ("A", "A"),
    ]
    for infix, expected in valid:
        result = converter.convert(infix)
        assert result == expected, f"[{infix}]: got [{result}], expected [{expected}]"
        print(f"  [{infix}] -> [{result}]")

    invalid = [
        "A + B ) C",
        "A + B ; C",
        "A + B @ C",
        "+ A B",
        "A + * B",
        "A + B /",
        "A B + C",
        "A + ) B * C (",
        "( A + B",
        "A + B )",
        "",
        "A +",
        "( )",
    ]
    for infix in invalid:
        try:
            converter.convert(infix)
        except ValueError as error:
            print(f"  [{infix}] -> ValueError: {error}")
        else:
            raise AssertionError(f"[{infix}] should raise ValueError")

    print("All infix converter tests passed.")


if __name__ == "__main__":
    _run_tests()
