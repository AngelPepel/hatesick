from VD_games.cli import welcome_user
from VD_games.games.gcd import gcd_game

def main():
    name = welcome_user()
    gcd_game(name)
