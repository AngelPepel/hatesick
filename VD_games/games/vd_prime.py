import random

GAME_NAME = "VD-prime"
DESCRIPTION = 'Answer "yes" if given number is prime. Otherwise answer "no".'

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def generate_question():
    num = random.randint(1, 100)
    correct = 'yes' if is_prime(num) else 'no'
    return str(num), correct

def play_game():
    print(GAME_NAME)
    print(DESCRIPTION)
    print()
    
    name = input("May I have your name? ").strip()
    print(f"Hello, {name}!")
    print()
    
    correct = 0
    rounds_to_win = 3
    
    while correct < rounds_to_win:
        question, answer = generate_question()
        print(f"Question: {question}")
        user = input("Your answer: ").strip().lower()
        
        if user == answer:
            print("Correct!")
            correct += 1
        else:
            print(f"'{user}' is wrong answer ;(.")
            print(f"Correct answer was '{answer}'.")
            print(f"Let's try again, {name}!")
            return
    
    print(f"Congratulations, {name}!")

if __name__ == "__main__":
    play_game()
