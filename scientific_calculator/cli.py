"""REPL entry point for the scientific calculator.

Expressions use named function-call syntax only (no ``eval``), e.g.::

    sin(45, deg)
    log(100)
    factorial(5)
"""

import re

from scientific_calculator import calculator

_CALL_PATTERN = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*\(\s*(.*?)\s*\)\s*$")

_FUNCTIONS = {
    "add": calculator.add,
    "subtract": calculator.subtract,
    "multiply": calculator.multiply,
    "divide": calculator.divide,
    "power": calculator.power,
    "sqrt": calculator.sqrt,
    "nth_root": calculator.nth_root,
    "log": calculator.log,
    "log10": calculator.log10,
    "log_base": calculator.log_base,
    "sin": calculator.sin,
    "cos": calculator.cos,
    "tan": calculator.tan,
    "asin": calculator.asin,
    "acos": calculator.acos,
    "atan": calculator.atan,
    "sinh": calculator.sinh,
    "cosh": calculator.cosh,
    "tanh": calculator.tanh,
    "factorial": calculator.factorial,
    "permutation": calculator.permutation,
    "combination": calculator.combination,
    "modulo": calculator.modulo,
    "floor_divide": calculator.floor_divide,
}

_CONSTANTS = {
    "PI": calculator.PI,
    "E": calculator.E,
}


def _parse_arg(token):
    token = token.strip()
    if token in _CONSTANTS:
        return _CONSTANTS[token]
    try:
        return int(token)
    except ValueError:
        pass
    try:
        return float(token)
    except ValueError:
        pass
    return token


def _split_args(raw_args):
    if raw_args == "":
        return []
    return [part.strip() for part in raw_args.split(",")]


def parse_expression(line):
    """Parse a named function-call expression into (name, args).

    Raises ``SyntaxError`` if ``line`` is not a valid function-call expression.
    """
    match = _CALL_PATTERN.match(line)
    if not match:
        raise SyntaxError(f"Invalid expression: {line!r}")
    name, raw_args = match.groups()
    args = [_parse_arg(token) for token in _split_args(raw_args)]
    return name, args


def evaluate(line):
    """Parse and dispatch ``line``, returning the numeric result."""
    name, args = parse_expression(line)
    if name not in _FUNCTIONS:
        raise SyntaxError(f"Unknown function: {name!r}")
    return _FUNCTIONS[name](*args)


def run():
    while True:
        try:
            line = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        stripped = line.strip()
        if stripped.lower() in ("exit", "quit"):
            break
        if not stripped:
            continue

        try:
            result = evaluate(stripped)
        except (ZeroDivisionError, ValueError, SyntaxError) as exc:
            print(f"Error: {exc}")
        else:
            print(result)


if __name__ == "__main__":
    run()
