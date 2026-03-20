"""Progression game module."""
import random


def generate_round():
    """Generate one round of the progression game."""
    length = random.randint(5, 10)
    start = random.randint(1, 50)
    step = random.randint(1, 10)
    
    # Генерируем прогрессию
    progression = []
    for i in range(length):
        progression.append(start + i * step)
    
    # Выбираем случайный элемент для замены
    hidden_index = random.randint(0, length - 1)
    correct_answer = str(progression[hidden_index])
    progression[hidden_index] = '..'
    
    # Формируем вопрос
    question = ' '.join(str(num) for num in progression)
    return question, correct_answer


DESCRIPTION = 'What number is missing in the progression?'
