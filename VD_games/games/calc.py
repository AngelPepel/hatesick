from random import randint, choice
from prompt import string

def calculate(a,b,oper):
    match oper:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b

def calc_game(name):
    print("What is the result of the expression?")

    for _ in range(3):
        a = randint(1, 50)
        b = randint(1,50)
        oper = choice(["+", "-", "*"])

        question = f"{a}{oper}{b}"
        correct = calculate(a, b, oper)
        print(f"Question: {question}")
        answer = string("Your answer: ")

        if answer != str(correct):
            print(f"'{answer} is wrong answer ;(. Correct answer: '{correct}'")
            print(f"Let's try again, {name}")
            return
        print("Correct")

    print(f"Congratulation, {name}")
