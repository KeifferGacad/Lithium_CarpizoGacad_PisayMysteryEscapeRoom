from escape_puzzle import EscapePuzzle

class CodeVault (EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", 5152)

    def display_puzzle(self):
        print("\n===== FINAL SECURITY LOCK =====" 
        "\nCombine the following clues:" 
        "\n1. Number of letters in the decoded message from Puzzle 1" \
        "\n2. Original security code from Puzzle 2"
        "\n3. Number of puzzles before this vault."
        "\nEnter the final four-digit code.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False
        
        user_answer = user_answer.strip()

        if len(user_answer) != 4 or not user_answer.isdigit():
            print("Invalid input. Enter a four digit code.")
            self.record_attempt()
            return False
        
        if user_answer == self.is_correct(user_answer):
            self.mark_solved()
            print("Congratulations! You've unlocked the vault and completed the escape room!")
            return True
        else:
            self.record_attempt()
            print("Incorrect code. Please try again.")
            return False
