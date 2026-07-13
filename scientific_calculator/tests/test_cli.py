import io
import unittest
from unittest.mock import patch

from scientific_calculator import cli


class TestParseExpression(unittest.TestCase):
    def test_parse_simple_call(self):
        name, args = cli.parse_expression("log(100)")
        self.assertEqual(name, "log")
        self.assertEqual(args, [100])

    def test_parse_multiple_args(self):
        name, args = cli.parse_expression("sin(45, deg)")
        self.assertEqual(name, "sin")
        self.assertEqual(args, [45, "deg"])

    def test_parse_float_arg(self):
        name, args = cli.parse_expression("sqrt(2.5)")
        self.assertEqual(name, "sqrt")
        self.assertEqual(args, [2.5])

    def test_parse_constant_arg(self):
        name, args = cli.parse_expression("sin(PI)")
        self.assertEqual(name, "sin")
        self.assertEqual(args, [cli.calculator.PI])

    def test_invalid_expression_raises_syntax_error(self):
        with self.assertRaises(SyntaxError):
            cli.parse_expression("not a call")


class TestEvaluate(unittest.TestCase):
    def test_evaluate_add(self):
        self.assertEqual(cli.evaluate("add(2, 3)"), 5.0)

    def test_evaluate_sin_deg(self):
        self.assertAlmostEqual(cli.evaluate("sin(90, deg)"), 1.0)

    def test_evaluate_factorial(self):
        self.assertEqual(cli.evaluate("factorial(5)"), 120)

    def test_evaluate_unknown_function(self):
        with self.assertRaises(SyntaxError):
            cli.evaluate("bogus(1)")

    def test_evaluate_propagates_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            cli.evaluate("divide(1, 0)")

    def test_evaluate_propagates_value_error(self):
        with self.assertRaises(ValueError):
            cli.evaluate("sqrt(-1)")


class TestRun(unittest.TestCase):
    def _run_with_inputs(self, inputs):
        with patch("builtins.input", side_effect=inputs), patch(
            "sys.stdout", new_callable=io.StringIO
        ) as fake_out:
            cli.run()
        return fake_out.getvalue()

    def test_successful_expression_prints_result(self):
        output = self._run_with_inputs(["log(100)", "exit"])
        self.assertIn(str(cli.calculator.log(100)), output)

    def test_zero_division_error_prints_prefixed_message(self):
        output = self._run_with_inputs(["divide(1, 0)", "exit"])
        self.assertIn("Error: Division by zero is undefined.", output)

    def test_value_error_prints_prefixed_message(self):
        output = self._run_with_inputs(["sqrt(-1)", "exit"])
        self.assertIn(
            "Error: Cannot take square root of a negative number.", output
        )

    def test_syntax_error_prints_prefixed_message(self):
        output = self._run_with_inputs(["not a call", "exit"])
        self.assertIn("Error:", output)

    def test_quit_terminates_loop(self):
        output = self._run_with_inputs(["quit"])
        self.assertEqual(output, "")

    def test_exit_case_insensitive(self):
        output = self._run_with_inputs(["EXIT"])
        self.assertEqual(output, "")


if __name__ == "__main__":
    unittest.main()
