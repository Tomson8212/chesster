from enum import IntEnum

# --- SCREEN SETTINGS ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
FPS = 60

# --- BOARD SETTINGS ---
ROWS = 8
COLS = 8
SQSIZE = SCREEN_WIDTH // COLS

# --- COLORS (R, G, B) ---
COLOR_BG_LIGHT = (234, 235, 200)
COLOR_BG_DARK = (119, 148, 85)
COLOR_GRID = (0, 0, 0)

# --- IDENTYFIKATORY OBIEKTÓW (MAPPING DO NUMPY) ---
# Używamy IntEnum, aby łatwo zapisywać to w macierzy int8
class Tile(IntEnum):
    EMPTY = 0
    WALL = 1       # Przeszkoda statyczna
    PLAYER = 2     # Pozycja gracza
    KEY = 3        # Klucz do zebrania
    EXIT = 4       # Wyjście (zablokowane/otwarte)
    ENEMY = 5      # Wieża
    VORTEX = 6     # Wir
    
    # Przedmioty (oznaczone np. ujemnymi lub wysokimi wartościami w innej warstwie, 
    # ale tu dla uproszczenia w jednej warstwie logicznej na start)
    ITEM_BOX = 7   # Znak zapytania

# --- USTAWIENIA GRY ---
INITIAL_MOVES = 30
KEYS_REQUIRED = 3