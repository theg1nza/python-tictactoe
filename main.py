class GameBoard:
    def __init__(self):
        self._board_rows = 3
        self._board_cols = 3
        self.board = [[0 for i in range(self._board_rows)] for j in range(self._board_cols)]  # Initialize game board as 2D arr of 3 rows and 3 cols


    '''
    Tries to insert piece GamePiece at position row, col.
    Returns:
    - True if GamePiece got successfully placed
    - False otherwise
    '''
    def insertPiece(self, row: int, col: int, piece: GamePiece) -> bool:
        if self.board[row][col] != 0:
            return False

        self.board[row][col] = piece


        return False # default fallback

    # Checks if a player has won/lost/stalemate



    class GamePiece:
        pass
        # piece "colour" (X, O, X lined, O lined)


