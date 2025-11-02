class GameBoard:
    def __init__(self):
        self._board_rows = 3
        self._board_cols = 3
        self._board = [[0 for i in range(self._board_rows)] for j in range(self._board_cols)]  # Initialize game board as 2D arr of 3 rows and 3 cols


    # Checks if a player has won/lost/stalemate

class GamePiece:
    pass
    # piece "colour" (X, O, X lined, O lined)

class GameAgent:
    pass
    # The GameAgent runs the game, manages the board and the pieces
    # and takes the 

