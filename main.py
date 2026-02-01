import pygame
import sys

# Importy z naszych modułów
from src.config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from src.logic.board import Board
from src.ui.renderer import Renderer

class Main:
    def __init__(self):
        # Inicjalizacja PyGame
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Chesster - Logic Game")
        self.clock = pygame.time.Clock()

        # Inicjalizacja modułów gry
        self.board = Board()          # Logika (Model)
        self.renderer = Renderer(self.screen) # Widok (View)

    def mainloop(self):
        while True:
            # 1. Obsługa zdarzeń
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                
                # --- NOWOŚĆ: Obsługa kliknięcia ---
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # Pobieramy pozycję myszki (x, y) w pikselach
                    pos = pygame.mouse.get_pos()
                    
                    # Przeliczamy piksele na indeksy macierzy
                    # np. kliknięcie w (150, 50) -> col 1, row 0
                    col = pos[0] // (SCREEN_WIDTH // 8)
                    row = pos[1] // (SCREEN_HEIGHT // 8)
                    
                    # Wywołujemy ruch w logice
                    self.board.move_player(row, col)

            # 2. Rysowanie
            self.renderer.draw_board(self.board)

            # 3. Aktualizacja ekranu
            pygame.display.update()
            self.clock.tick(FPS)

if __name__ == "__main__":
    game = Main()
    game.mainloop()