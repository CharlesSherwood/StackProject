"""Evaluate postfix (Reverse Polish) arithmetic expressions with a Stack."""

import re

from stack import Stack

_NUMBER = re.compile(r"^\d+(\.\d+)?$")

