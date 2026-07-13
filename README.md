# Scientific Calculator

A standalone Python scientific calculator with no external dependencies.

## Usage

Run the interactive CLI:

```bash
python3 -m scientific_calculator.cli
```

Enter expressions using named function-call syntax, e.g.:

```
> sin(45, deg)
0.7071067811865475
> log(100)
4.605170185988092
> factorial(5)
120
> exit
```

## Running tests

```bash
python3 -m unittest discover -s scientific_calculator/tests -t .
```
