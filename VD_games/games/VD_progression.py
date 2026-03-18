import random

GAME_NAME = "VD-progression"
DESCRIPTION = "What number is missing in the progression?"

def generate_progression(start, step, length):
    """Генерирует арифметическую прогрессию"""
    return [start + i * step for i in range(length)]

def generate_question():
    """Создаёт вопрос с пропущенным числом в прогрессии"""
    length = random.randint(5, 15)
    start = random.randint(1, 20)
    step = random.randint(1, 10)

    progression = generate_progression(start, step, length)
    hidden_index = random.randint(0, length - 1)
    correct_answer = str(progression[hidden_index])
    
    display_progression = progression.copy()
    display_progression[hidden_index] = ".."
    question = " ".join(str(x) for x in display_progression)
    
    return question, correct_answer

def play_game():
    """Основной игровой цикл"""
    print(GAME_NAME)
    print(DESCRIPTION)
    print()
    
    player_name = input("May I have your name? ").strip()
    print(f"Hello, {player_name}!")
    print()
    
    correct_answers = 0
    rounds_to_win = 3
    
    while correct_answers < rounds_to_win:
        question, correct_answer = generate_question()
        print(f"Question: {question}")
        
        user_answer = input("Your answer: ").strip()
        
        if user_answer == correct_answer:
            print("Correct!")
            correct_answers += 1
        else:
            print(f"'{user_answer}' is wrong answer ;(.")
            print(f"Correct answer was '{correct_answer}'.")
            print(f"Let's try again, {player_name}!")
            return
    
    print(f"Congratulations, {player_name}!")

def main():
    """Точка входа для скрипта VD-progression"""
    play_game()

if __name__ == "__main__":
    main()
