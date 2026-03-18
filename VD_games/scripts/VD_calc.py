from VD_games.cli import welcome_user
from VD_games.games.calc import calc_game

def main():
	name = welcome_user()
	calc_game(name)
