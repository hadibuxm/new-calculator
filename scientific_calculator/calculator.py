"""Core scientific calculator functions (Python standard library only)."""

import math

# ---------------------------------------------------------------------------
# 8. Constants
# ---------------------------------------------------------------------------

PI = math.pi
E = math.e


# ---------------------------------------------------------------------------
# 1. Basic arithmetic
# ---------------------------------------------------------------------------

def add(a, b):
    return float(a + b)


def subtract(a, b):
    return float(a - b)


def multiply(a, b):
    return float(a * b)


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is undefined.")
    return float(a / b)


# ---------------------------------------------------------------------------
# 2. Power and root operations
# ---------------------------------------------------------------------------

def power(base, exp):
    return float(base ** exp)


def sqrt(x):
    if x < 0:
        raise ValueError("Cannot take square root of a negative number.")
    return float(math.sqrt(x))


def nth_root(x, n):
    if n == 0:
        raise ValueError("Root degree cannot be zero.")
    return float(x ** (1 / n))


# ---------------------------------------------------------------------------
# 3. Logarithmic operations
# ---------------------------------------------------------------------------

def log(x):
    if x <= 0:
        raise ValueError("Logarithm undefined for non-positive values.")
    return float(math.log(x))


def log10(x):
    if x <= 0:
        raise ValueError("Logarithm undefined for non-positive values.")
    return float(math.log10(x))


def log_base(x, base):
    if x <= 0:
        raise ValueError("Logarithm undefined for non-positive values.")
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1.")
    return float(math.log(x, base))


# ---------------------------------------------------------------------------
# 4. Trigonometric operations
# ---------------------------------------------------------------------------

_TAN_DOMAIN_EPSILON = 1e-9


def _to_radians(x, unit):
    if unit == "deg":
        return math.radians(x)
    return x


def sin(x, unit="rad"):
    return float(math.sin(_to_radians(x, unit)))


def cos(x, unit="rad"):
    return float(math.cos(_to_radians(x, unit)))


def tan(x, unit="rad"):
    x_rad = _to_radians(x, unit)
    if math.isclose(math.cos(x_rad), 0, abs_tol=_TAN_DOMAIN_EPSILON):
        raise ValueError("Tangent undefined at this angle.")
    return float(math.tan(x_rad))


def asin(x):
    if abs(x) > 1:
        raise ValueError("Input must be in the range [-1, 1].")
    return float(math.asin(x))


def acos(x):
    if abs(x) > 1:
        raise ValueError("Input must be in the range [-1, 1].")
    return float(math.acos(x))


def atan(x):
    return float(math.atan(x))


# ---------------------------------------------------------------------------
# 5. Hyperbolic operations
# ---------------------------------------------------------------------------

def sinh(x):
    return float(math.sinh(x))


def cosh(x):
    return float(math.cosh(x))


def tanh(x):
    return float(math.tanh(x))


# ---------------------------------------------------------------------------
# 6. Factorial and combinatorics
# ---------------------------------------------------------------------------

def _validate_nonneg_int(n):
    if isinstance(n, bool):
        return False
    if isinstance(n, int):
        return n >= 0
    if isinstance(n, float):
        return n.is_integer() and n >= 0
    return False


def factorial(n):
    if not _validate_nonneg_int(n):
        raise ValueError("Factorial is defined for non-negative integers only.")
    return math.factorial(int(n))


def permutation(n, r):
    if not _validate_nonneg_int(n) or not _validate_nonneg_int(r) or r > n:
        raise ValueError("Invalid values for n and r.")
    return math.factorial(int(n)) // math.factorial(int(n) - int(r))


def combination(n, r):
    if not _validate_nonneg_int(n) or not _validate_nonneg_int(r) or r > n:
        raise ValueError("Invalid values for n and r.")
    n, r = int(n), int(r)
    return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))


# ---------------------------------------------------------------------------
# 7. Modulo and integer division
# ---------------------------------------------------------------------------

def modulo(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is undefined.")
    return a % b


def floor_divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is undefined.")
    return a // b
