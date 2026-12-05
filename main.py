from game_system import view_attempts, solve_current_puzzle, view_progress
from cipher_puzzle import CipherPuzzle

def main(): # This function runs the main game loop and allows the player to choose between viewing progress, solving the current puzzle, viewing incorrect attempts, or exiting the game.
    while True:
        print("\n=============================" 
        "\nPISAY MYSTERY ESCAPE ROOM"
        "\n====================================" 
        "\n1. View Puzzle Progress" 
        "\n2. Solve Current Puzzle" 
        "\n3. View Incorrect Attempts " 
        "\n4. Exit Game"
        "\n====================================")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            view_progress()
        elif choice == "2":
            solve_current_puzzle()
        elif choice == "3":
            view_attempts()
        elif choice == "4":
            print("Exiting the game. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()