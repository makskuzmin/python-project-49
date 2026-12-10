import random

DESCRIPTION = "What number is missing in the progression?"
MIN_START = 1
MAX_START = 50
MIN_STEP = 1
MAX_STEP = 10
PROGRESSION_LENGTH = 10
ROUNDS_COUNT = 3


def build_progression(start, step, length):
    return [start + index * step for index in range(length)]


def generate_round():
    start = random.randint(MIN_START, MAX_START)
    step = random.randint(MIN_STEP, MAX_STEP)
    progression = build_progression(start, step, PROGRESSION_LENGTH)

    hidden_index = random.randrange(len(progression))
    correct_answer = str(progression[hidden_index])

    formatted_items = [
        ".." if index == hidden_index else str(value)
        for index, value in enumerate(progression)
    ]
    question = " ".join(formatted_items)

    return question, correct_answer
