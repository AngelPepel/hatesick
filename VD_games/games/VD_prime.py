import random
from VD_games.engine import run_game

GAME_NAME = "VD-prime"
DESCRIPTION = 'Answer "yes" if given number is prime. Otherwise answer "no".'

def is_prime(question):
    if question < 2:
        return False
    for i in range(2, int(question ** 0.5) + 1):
        if question % i == 0:
            return False
    return True

def generate_question():
    question = random.randint(1, 100)
    correct_answer = 'yes' if is_prime(question) else 'no'
    return str(question), correct_answer

def main():
    run_game(DESCRIPTION, generate_question)

if name == "main":
    main()
