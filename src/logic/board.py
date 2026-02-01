import numpy as np
from src.config import *

class Board:
    def __init__(self):
        self.grid = np.zeros((ROWS, COLS), dtype=np.int8)
        self.player_pos = None  # Tu będziemy trzymać (row, col) gracza
        
        self._init_test_level()

    def _init_test_level(self):
        # Ustawienie gracza
        self.player_pos = (0, 0)
        self.grid[self.player_pos] = Tile.PLAYER
        
        # Przeszkody i obiekty
        self.grid[2, 2] = Tile.WALL
        self.grid[2, 3] = Tile.WALL
        self.grid[3, 2] = Tile.WALL
        self.grid[5, 5] = Tile.KEY
        self.grid[7, 7] = Tile.EXIT

    def move_player(self, row, col):
        """
        Próbuje przesunąć gracza na pole (row, col).
        Zwraca True jeśli ruch się udał, False jeśli był niedozwolony.
        """
        if not self.is_valid_move(row, col):
            print(f"Ruch na {row, col} zablokowany!")
            return False

        # 1. Czyścimy stare pole w macierzy
        old_row, old_col = self.player_pos
        self.grid[old_row, old_col] = Tile.EMPTY

        # 2. Ustawiamy gracza na nowym polu
        self.grid[row, col] = Tile.PLAYER
        
        # 3. Aktualizujemy zapamiętaną pozycję
        self.player_pos = (row, col)
        
        print(f"Gracz przesunięty na: {self.player_pos}")
        return True

    def is_valid_move(self, target_row, target_col):
        """Sprawdza reguły gry (Skoczek + ściany)"""
        
        # 1. Czy mieścimy się w planszy?
        if not (0 <= target_row < ROWS and 0 <= target_col < COLS):
            return False

        # 2. Czy to ruch skoczka? (Matematyka: delta row i delta col)
        current_row, current_col = self.player_pos
        d_row = abs(target_row - current_row)
        d_col = abs(target_col - current_col)

        # Skoczek porusza się o 2 w jedną stronę i 1 w drugą.
        # Czyli możliwe kombinacje (d_row, d_col) to (1, 2) lub (2, 1).
        # Suma kwadratów zawsze wynosi 5 (1^2 + 2^2 = 5).
        is_knight_move = (d_row * d_row + d_col * d_col) == 5

        if not is_knight_move:
            return False

        # 3. Czy cel to ściana?
        target_content = self.grid[target_row, target_col]
        if target_content == Tile.WALL:
            return False

        return True