import random
import tkinter as tk
from tkinter import messagebox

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

    def print_board(self):
        print("\nTabuleiro Atual:")
        for i in range(0, 9, 3):
            row = [self.board[i+j] if self.board[i+j] != "" else " " for j in range(3)]
            print(f" {row[0]} | {row[1]} | {row[2]} ")
            if i < 6:
                print("---+---+---")
        print()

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


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Velha")
        self.root.geometry("400x570")
        self.root.resizable(False, False)
        self.root.configure(bg="#1E1E1E")

        self.logic = TicTacToeLogic()
        self.mode = tk.StringVar(value="PvE")  # PvE ou PvP
        self.difficulty = tk.StringVar(value="Hard")  # Easy ou Hard

        self.player1_wins = 0
        self.player2_wins = 0
        self.draws = 0

        self.create_widgets()

    def create_widgets(self):
        # Config Frame
        config_frame = tk.Frame(self.root, bg="#1E1E1E")
        config_frame.pack(fill="x", pady=10)

        tk.Label(config_frame, text="Modo:", bg="#1E1E1E", fg="#E0E0E0", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10, pady=2, sticky="w")
        pvp_radio = tk.Radiobutton(config_frame, text="Jogador vs Jogador", variable=self.mode, value="PvP", bg="#1E1E1E", fg="#E0E0E0", selectcolor="#2D2D2D", activebackground="#1E1E1E", activeforeground="#E0E0E0", command=self.reset_game)
        pvp_radio.grid(row=0, column=1, padx=5, pady=2, sticky="w")
        pve_radio = tk.Radiobutton(config_frame, text="Jogador vs Computador", variable=self.mode, value="PvE", bg="#1E1E1E", fg="#E0E0E0", selectcolor="#2D2D2D", activebackground="#1E1E1E", activeforeground="#E0E0E0", command=self.reset_game)
        pve_radio.grid(row=0, column=2, padx=5, pady=2, sticky="w")

        tk.Label(config_frame, text="IA:", bg="#1E1E1E", fg="#E0E0E0", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=10, pady=2, sticky="w")
        easy_radio = tk.Radiobutton(config_frame, text="Fácil (Aleatório)", variable=self.difficulty, value="Easy", bg="#1E1E1E", fg="#E0E0E0", selectcolor="#2D2D2D", activebackground="#1E1E1E", activeforeground="#E0E0E0")
        easy_radio.grid(row=1, column=1, padx=5, pady=2, sticky="w")
        hard_radio = tk.Radiobutton(config_frame, text="Difícil (Minimax)", variable=self.difficulty, value="Hard", bg="#1E1E1E", fg="#E0E0E0", selectcolor="#2D2D2D", activebackground="#1E1E1E", activeforeground="#E0E0E0")
        hard_radio.grid(row=1, column=2, padx=5, pady=2, sticky="w")

        # Tabuleiro Frame
        self.board_frame = tk.Frame(self.root, bg="#1E1E1E", padx=20, pady=10)
        self.board_frame.pack()

        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                self.board_frame,
                text="",
                font=("Arial", 28, "bold"),
                bg="#2D2D2D",
                fg="#E0E0E0",
                activebackground="#3D3D3D",
                activeforeground="#E0E0E0",
                bd=0,
                relief="flat",
                width=4,
                height=2,
                command=lambda pos=i: self.on_click(pos)
            )
            row = i // 3
            col = i % 3
            btn.grid(row=row, column=col, padx=5, pady=5)
            self.buttons.append(btn)

        # Status Label
        self.status_label = tk.Label(self.root, text="Turno do Jogador X", bg="#1E1E1E", fg="#E0E0E0", font=("Arial", 12, "bold"), pady=10)
        self.status_label.pack()

        # Placar Frame
        scoreboard_frame = tk.Frame(self.root, bg="#1E1E1E", pady=5)
        scoreboard_frame.pack(fill="x")

        self.score_label = tk.Label(scoreboard_frame, text="Placar - X: 0 | Computador: 0 | Empates: 0", bg="#1E1E1E", fg="#E0E0E0", font=("Arial", 11))
        self.score_label.pack()

        # Reset Button
        self.reset_btn = tk.Button(self.root, text="Reiniciar Partida", font=("Arial", 11, "bold"), bg="#FF2D55", fg="#FFFFFF", activebackground="#E02447", activeforeground="#FFFFFF", bd=0, relief="flat", padx=10, pady=5, command=self.reset_game)
        self.reset_btn.pack(pady=10)

    def on_click(self, pos):
        if self.logic.board[pos] != "" or self.logic.check_winner() or self.logic.check_draw():
            return

        current = self.logic.current_player
        if self.logic.make_move(pos):
            self.update_button(pos, current)
            if self.check_game_over():
                return

            if self.mode.get() == "PvE" and self.logic.current_player == "O":
                self.root.after(300, self.ai_move)

    def ai_move(self):
        if self.logic.check_winner() or self.logic.check_draw():
            return

        if self.difficulty.get() == "Easy":
            move = self.logic.get_random_move()
        else:
            move = self.logic.get_minimax_move()

        if move is not None:
            current = self.logic.current_player
            if self.logic.make_move(move):
                self.update_button(move, current)
                self.check_game_over()

    def update_button(self, pos, player):
        color = "#00E5FF" if player == "X" else "#FF2D55"
        self.buttons[pos].config(text=player, state="disabled", disabledforeground=color)
        p_name = "X" if self.logic.current_player == "X" else ("O" if self.mode.get() == "PvP" else "Computador")
        self.status_label.config(text=f"Turno do {p_name}")
        self.logic.print_board()

    def check_game_over(self):
        winner = self.logic.check_winner()
        if winner:
            winner_name = "Jogador X" if winner == "X" else ("Jogador O" if self.mode.get() == "PvP" else "Computador")
            self.status_label.config(text=f"{winner_name} venceu!")
            if winner == "X":
                self.player1_wins += 1
            else:
                self.player2_wins += 1
            self.update_score()
            self.disable_board()
            messagebox.showinfo("Fim de Jogo", f"O {winner_name} venceu a partida!")
            return True
        elif self.logic.check_draw():
            self.status_label.config(text="Empate!")
            self.draws += 1
            self.update_score()
            self.disable_board()
            messagebox.showinfo("Fim de Jogo", "O jogo terminou em empate!")
            return True
        return False

    def update_score(self):
        p2_name = "O" if self.mode.get() == "PvP" else "Computador"
        self.score_label.config(text=f"Placar - X: {self.player1_wins} | {p2_name}: {self.player2_wins} | Empates: {self.draws}")

    def disable_board(self):
        for btn in self.buttons:
            btn.config(state="disabled")

    def reset_game(self):
        self.logic.reset()
        for btn in self.buttons:
            btn.config(text="", state="normal", bg="#2D2D2D")
        self.status_label.config(text="Turno do Jogador X")
        self.update_score()

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()
