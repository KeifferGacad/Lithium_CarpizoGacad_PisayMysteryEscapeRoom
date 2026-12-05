from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle): #Child class
    def __init__(self):
        super().__init__("Cipher Puzzle", "PISAY")

    def display_puzzle(self):
        print("====CIPHER TERMINAL====")
        print()
        print("Decrypt the encrypted message:")
        print("QJTBZ")
        print()
        print("Hint: Move each letter one position backward in the alphabet")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False
        
        user_answer = user_answer.strip().upper()
        
        if self.is_correct(user_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
    