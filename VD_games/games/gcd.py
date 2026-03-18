from random import randint
from prompt import string

def find_gcd(a, b):
    while b:
        a,b = b, a%b
    return a

def gcd_game(name):
    print("Find the gratest common divisor of given number")

    for _ in range(3):
        a = randint(1, 50)
        b = randint(1, 50)

        correct = find_gcd(a, b)
        print(f"Question: {a} {b}")
        answer = string("Your answer: ")

        if answer != str(correct):
            print (f"'{answer} is wrong answer ;(. Correct answer was '{correct}''")
            print(f"Let's try again, {name}")
            return
        print("Correct")

    print(f"Congratulation, {name}")
