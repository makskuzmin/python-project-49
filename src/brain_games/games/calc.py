import random

DESCRIPTION = "What is the result of the expression?"

OPERATORS = ("+", "-", "*")
MIN_NUMBER = 1
MAX_NUMBER = 25
ROUNDS_COUNT = 3


def calculate(a, b, operator):
    match operator:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case _:
            raise ValueError(f"Unknown operator: {operator}")


def generate_round():
    a = random.randint(MIN_NUMBER, MAX_NUMBER)
    b = random.randint(MIN_NUMBER, MAX_NUMBER)
    operator = random.choice(OPERATORS)
    question = f"{a} {operator} {b}"
    return question, str(calculate(a, b, operator))
