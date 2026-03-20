"""Main entry point for VD-games."""
from games import engine, prime, progression


def main():
    """Run the selected game."""
    print("Choose a game:")
    print("1. Prime game")
    print("2. Progression game")
    
    choice = input("Your choice (1 or 2): ")
    
    if choice == '1':
        engine.run_game(prime.DESCRIPTION, prime.generate_round)
    elif choice == '2':
        engine.run_game(progression.DESCRIPTION, progression.generate_round)
    else:
        print("Invalid choice!")


if __name__ == '__main__':
    main()
