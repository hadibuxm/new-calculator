import math
import unittest

from scientific_calculator import calculator


class TestArithmetic(unittest.TestCase):
    def test_add(self):
        result = calculator.add(2, 3)
        self.assertEqual(result, 5.0)
        self.assertIsInstance(result, float)

    def test_subtract(self):
        result = calculator.subtract(5, 3)
        self.assertEqual(result, 2.0)
        self.assertIsInstance(result, float)

    def test_multiply(self):
        result = calculator.multiply(4, 3)
        self.assertEqual(result, 12.0)
        self.assertIsInstance(result, float)

    def test_divide(self):
        result = calculator.divide(6, 3)
        self.assertEqual(result, 2.0)
        self.assertIsInstance(result, float)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError) as ctx:
            calculator.divide(1, 0)
        self.assertEqual(str(ctx.exception), "Division by zero is undefined.")


class TestPowerAndRoot(unittest.TestCase):
    def test_power(self):
        self.assertEqual(calculator.power(2, 3), 8.0)

    def test_sqrt(self):
        self.assertEqual(calculator.sqrt(9), 3.0)

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.sqrt(-1)
        self.assertEqual(
            str(ctx.exception), "Cannot take square root of a negative number."
        )

    def test_nth_root(self):
        self.assertAlmostEqual(calculator.nth_root(27, 3), 3.0)

    def test_nth_root_zero_degree(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.nth_root(8, 0)
        self.assertEqual(str(ctx.exception), "Root degree cannot be zero.")


class TestLogarithms(unittest.TestCase):
    def test_log(self):
        self.assertAlmostEqual(calculator.log(math.e), 1.0)

    def test_log_non_positive(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.log(0)
        self.assertEqual(
            str(ctx.exception), "Logarithm undefined for non-positive values."
        )

    def test_log10(self):
        self.assertAlmostEqual(calculator.log10(100), 2.0)

    def test_log10_non_positive(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.log10(-1)
        self.assertEqual(
            str(ctx.exception), "Logarithm undefined for non-positive values."
        )

    def test_log_base(self):
        self.assertAlmostEqual(calculator.log_base(8, 2), 3.0)

    def test_log_base_non_positive_x(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.log_base(0, 2)
        self.assertEqual(
            str(ctx.exception), "Logarithm undefined for non-positive values."
        )

    def test_log_base_invalid_base_zero(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.log_base(5, 0)
        self.assertEqual(
            str(ctx.exception),
            "Logarithm base must be positive and not equal to 1.",
        )

    def test_log_base_invalid_base_one(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.log_base(5, 1)
        self.assertEqual(
            str(ctx.exception),
            "Logarithm base must be positive and not equal to 1.",
        )


class TestTrigonometry(unittest.TestCase):
    def test_sin_deg(self):
        self.assertAlmostEqual(calculator.sin(90, unit="deg"), 1.0)

    def test_sin_rad(self):
        self.assertAlmostEqual(calculator.sin(math.pi / 2, unit="rad"), 1.0)

    def test_cos_deg(self):
        self.assertAlmostEqual(calculator.cos(0, unit="deg"), 1.0)

    def test_tan_deg(self):
        self.assertAlmostEqual(calculator.tan(45, unit="deg"), 1.0)

    def test_tan_undefined(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.tan(90, unit="deg")
        self.assertEqual(str(ctx.exception), "Tangent undefined at this angle.")

    def test_asin(self):
        self.assertAlmostEqual(calculator.asin(1), math.pi / 2)

    def test_asin_out_of_range(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.asin(2)
        self.assertEqual(str(ctx.exception), "Input must be in the range [-1, 1].")

    def test_acos(self):
        self.assertAlmostEqual(calculator.acos(1), 0.0)

    def test_acos_out_of_range(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.acos(-2)
        self.assertEqual(str(ctx.exception), "Input must be in the range [-1, 1].")

    def test_atan(self):
        self.assertAlmostEqual(calculator.atan(1), math.pi / 4)

    def test_returns_float(self):
        self.assertIsInstance(calculator.sin(0), float)


class TestHyperbolic(unittest.TestCase):
    def test_sinh(self):
        self.assertEqual(calculator.sinh(1), math.sinh(1))

    def test_cosh(self):
        self.assertEqual(calculator.cosh(1), math.cosh(1))

    def test_tanh(self):
        self.assertEqual(calculator.tanh(1), math.tanh(1))


class TestFactorialAndCombinatorics(unittest.TestCase):
    def test_factorial(self):
        self.assertEqual(calculator.factorial(5), 120)

    def test_factorial_negative(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.factorial(-1)
        self.assertEqual(
            str(ctx.exception),
            "Factorial is defined for non-negative integers only.",
        )

    def test_factorial_non_integer(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.factorial(2.5)
        self.assertEqual(
            str(ctx.exception),
            "Factorial is defined for non-negative integers only.",
        )

    def test_permutation(self):
        self.assertEqual(calculator.permutation(5, 2), 20)

    def test_permutation_invalid(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.permutation(2, 5)
        self.assertEqual(str(ctx.exception), "Invalid values for n and r.")

    def test_combination(self):
        self.assertEqual(calculator.combination(5, 2), 10)

    def test_combination_invalid_negative(self):
        with self.assertRaises(ValueError) as ctx:
            calculator.combination(-1, 2)
        self.assertEqual(str(ctx.exception), "Invalid values for n and r.")


class TestModuloAndFloorDivision(unittest.TestCase):
    def test_modulo(self):
        self.assertEqual(calculator.modulo(10, 3), 1)

    def test_modulo_by_zero(self):
        with self.assertRaises(ZeroDivisionError) as ctx:
            calculator.modulo(10, 0)
        self.assertEqual(str(ctx.exception), "Division by zero is undefined.")

    def test_floor_divide(self):
        self.assertEqual(calculator.floor_divide(10, 3), 3)

    def test_floor_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError) as ctx:
            calculator.floor_divide(10, 0)
        self.assertEqual(str(ctx.exception), "Division by zero is undefined.")


class TestConstants(unittest.TestCase):
    def test_pi(self):
        self.assertEqual(calculator.PI, math.pi)

    def test_e(self):
        self.assertEqual(calculator.E, math.e)


if __name__ == "__main__":
    unittest.main()
