import pygame
from src.config import *

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        
        # Słownik kolorów dla debugowania (zastąpimy to grafikami później)
        self.colors = {
            Tile.WALL: (100, 100, 100),   # Szary
            Tile.PLAYER: (50, 100, 250),  # Niebieski
            Tile.KEY: (255, 215, 0),      # Złoty
            Tile.EXIT: (0, 0, 0),         # Czarny
            Tile.ENEMY: (200, 50, 50),    # Czerwony
            Tile.VORTEX: (100, 0, 150)    # Fioletowy
        }

    def draw_board(self, board):
        """Główna metoda rysująca wszystko na podstawie stanu planszy"""
        self._draw_grid()
        self._draw_pieces(board)

    def _draw_grid(self):
        """Rysuje szachownicę"""
        for row in range(ROWS):
            for col in range(COLS):
                # Wybór koloru pola (szachownica)
                color = COLOR_BG_LIGHT if (row + col) % 2 == 0 else COLOR_BG_DARK
                
                rect = (col * SQSIZE, row * SQSIZE, SQSIZE, SQSIZE)
                pygame.draw.rect(self.screen, color, rect)

    def _draw_pieces(self, board):
        """Iteruje przez macierz NumPy i rysuje obiekty"""
        # NumPy pozwala iterować bardzo szybko, ale tutaj potrzebujemy współrzędnych,
        # więc klasyczna pętla jest czytelniejsza dla rysowania.
        for row in range(ROWS):
            for col in range(COLS):
                tile_type = board.grid[row, col]
                
                # Jeśli pole nie jest puste, rysujemy obiekt
                if tile_type != Tile.EMPTY:
                    self._draw_object(col, row, tile_type)

    def _draw_object(self, col, row, tile_type):
        """Rysuje konkretny kształt w zależności od typu pola"""
        center_x = col * SQSIZE + SQSIZE // 2
        center_y = row * SQSIZE + SQSIZE // 2
        radius = SQSIZE // 3
        
        color = self.colors.get(tile_type, (255, 255, 255))

        if tile_type == Tile.WALL:
            # Mur rysujemy jako kwadrat wypełniający całe pole
            rect = (col * SQSIZE, row * SQSIZE, SQSIZE, SQSIZE)
            pygame.draw.rect(self.screen, color, rect)
            # Dodajemy obramowanie
            pygame.draw.rect(self.screen, (50, 50, 50), rect, 3)
            
        else:
            # Gracz, klucze itp. jako koła (na razie)
            pygame.draw.circle(self.screen, color, (center_x, center_y), radius)