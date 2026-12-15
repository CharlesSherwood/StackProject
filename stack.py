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
