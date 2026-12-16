"""Stack ADT implemented as an adapter over a Python list.

Clients must use only the public stack operations (push, pop, peek,
is_empty, size), never the underlying list.
"""


class Stack:
    """A last-in, first-out (LIFO) collection of items."""

    def __init__(self):
        """Create an empty stack."""
        self._items = []

    def push(self, item):
        """Add item to the top of the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item.

        Precondition: the stack is not empty.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it.

        Precondition: the stack is not empty.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("peek at an empty stack")
        return self._items[-1]

    def is_empty(self):
        """Return True if the stack has no items, otherwise False."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)


def _run_tests():
    """Verify every stack operation, including empty-stack errors."""
    s = Stack()
    assert s.is_empty() and s.size() == 0, "new stack should be empty"

    s.push(1)
    assert not s.is_empty() and s.size() == 1, "push should change size"

    s.push(2)
    s.push(3)
    assert s.size() == 3
    assert s.peek() == 3, "peek returns the top item"
    assert s.size() == 3, "peek must not remove the item"

    assert [s.pop(), s.pop(), s.pop()] == [3, 2, 1], "pop is LIFO order"
    assert s.is_empty() and s.size() == 0, "empty after removing everything"

    for operation in (s.pop, s.peek):
        try:
            operation()
        except IndexError as error:
            print(f"  {operation.__name__}() on empty stack -> IndexError: {error}")
        else:
            raise AssertionError(f"{operation.__name__}() should raise IndexError")

    print("All stack tests passed.")


if __name__ == "__main__":
    _run_tests()
