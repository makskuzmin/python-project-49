import math
import random

DESCRIPTION = "Find the greatest common divisor of given numbers."
MIN_NUMBER = 1
MAX_NUMBER = 100
ROUNDS_COUNT = 3


def generate_round():
    first_num = random.randint(MIN_NUMBER, MAX_NUMBER)
    second_num = random.randint(MIN_NUMBER, MAX_NUMBER)

    question = f"{first_num} {second_num}"
    correct_answer = str(math.gcd(first_num, second_num))
    return question, correct_answer
