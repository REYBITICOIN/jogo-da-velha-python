import random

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

    def get_random_move(self):
        empty_indices = [i for i, val in enumerate(self.board) if val == ""]
        if empty_indices:
            return random.choice(empty_indices)
        return None

    def get_minimax_move(self):
        best_score = float("-inf")
        best_move = None
        # O computador joga como "O" contra o jogador "X"
        ai_player = self.current_player
        opponent = "X" if ai_player == "O" else "O"

        for i in range(9):
            if self.board[i] == "":
                self.board[i] = ai_player
                score = self._minimax(0, False, ai_player, opponent)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    best_move = i
        return best_move

    def _minimax(self, depth, is_maximizing, ai_player, opponent):
        winner = self.check_winner()
        if winner == ai_player:
            return 1
        if winner == opponent:
            return -1
        if self.check_draw():
            return 0

        if is_maximizing:
            best_score = float("-inf")
            for i in range(9):
                if self.board[i] == "":
                      self.board[i] = ai_player
                      score = self._minimax(depth + 1, False, ai_player, opponent)
                      self.board[i] = ""
                      best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(9):
                if self.board[i] == "":
                      self.board[i] = opponent
                      score = self._minimax(depth + 1, True, ai_player, opponent)
                      self.board[i] = ""
                      best_score = min(score, best_score)
            return best_score

