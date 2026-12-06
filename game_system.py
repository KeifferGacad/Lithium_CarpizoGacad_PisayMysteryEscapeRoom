from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()


escape_puzzles = [cipher_terminal, logic_console, final_vault]


def run_puzzle(puzzle): # This function runs the puzzle and checks the answer
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")


    result = puzzle.check_answer(user_answer)


    if result:
        print(f"\nCongratulations! You've solved the {puzzle.puzzle_name}!")
           
    else:
        print(f"\nSorry, that's not correct. You have {3 - puzzle.get_attempts()} attempts left.")
        print(f"\nIncorrect attempts: {puzzle.get_attempts()}")


    if puzzle.is_locked_out():
        print("\nTOO MANY INCORRECT ATTEMPTS! You have been locked out of the puzzle.")


    return result
   
def get_current_puzzle (): # This function returns the current puzzle that is not slolved yet


    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None


def view_progress(): # This function displays the progress of the player in solving the puzzles
    print("\n===== PUZZLE PROGRESS =====")
    found_current = False
    number = 1

    for puzzle in escape_puzzles:
        if puzzle.get_status():
            status = "SOLVED"
        elif found_current == False:
            found_current = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
                
        else:
            status = "LOCKED"

        print(f"{str(number)}. {puzzle.puzzle_name} - {status}")
        number += 1


def view_attempts(): # This function displays the number of incorrect attempts for each puzzle and the total amount of incorrect attempts
    print("\n===== INCORRECT ATTEMPTS =====")
    total = 0

    for puzzle in escape_puzzles:  
        print(f"{puzzle.puzzle_name}: {puzzle.get_attempts()}")
        total += puzzle.get_attempts()

    print(f"Total incorrect attempts: {total}")

def solve_current_puzzle(): # This function allows the player to solve the current puzzle and checks if the answer is correct
    current_puzzle = get_current_puzzle()

    if current_puzzle is None:
        print("\n=============================")
        print("All puzzles have been solved!")
        print("=============================")
        return

    if current_puzzle.is_locked_out():
        print(f"You have been locked out of the {current_puzzle.puzzle_name}.")
        return

    result = run_puzzle(current_puzzle)

    if result:
        next_puzzle = get_current_puzzle()

        if next_puzzle is None:
            print(f"\nCongratulations! You've solved the {current_puzzle.puzzle_name}!")
            print("=============================")
            print("ESCAPE SUCCESSFUL!")
            print("You have unlocked the laboratory")
            print("=============================")
        else:
            print("\nThe next puzzle is available.")

    else:
        print("\nReturning to menu...")


