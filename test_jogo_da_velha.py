from jogo_da_velha import TicTacToeLogic

def test_check_winner_row():
    logic = TicTacToeLogic()
    logic.board = ["X", "X", "X", "", "", "", "", "", ""]
    assert logic.check_winner() == "X"

def test_check_winner_col():
    logic = TicTacToeLogic()
    logic.board = ["O", "", "", "O", "", "", "O", "", ""]
    assert logic.check_winner() == "O"

def test_check_draw():
    logic = TicTacToeLogic()
    logic.board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    assert logic.check_winner() is None
    assert logic.check_draw() is True
