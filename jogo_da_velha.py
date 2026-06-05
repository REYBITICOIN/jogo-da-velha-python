class TicTacToeLogic:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [""] * 9
        self.current_player = "X"

    def make_move(self, position):
        if 0 <= position < 9 and self.board[position] == "":
            self.board[position] = self.current_player
            self.current_player = "O" if self.current_player == "X" else "X"
            return True
        return False

    def check_winner(self):
        win_states = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8], # Linhas
            [0, 3, 6], [1, 4, 7], [2, 5, 8], # Colunas
            [0, 4, 8], [2, 4, 6]             # Diagonais
        ]
        for state in win_states:
            if self.board[state[0]] == self.board[state[1]] == self.board[state[2]] != "":
                return self.board[state[0]]
        return None

    def check_draw(self):
        return "" not in self.board and self.check_winner() is None
