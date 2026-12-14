import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("ChessieEngine")

running = True

pieces = {
    'nothing': [0, 0],
    'wpawn': [2, 1],
    'wknight': [5, 2],
    'wbishop': [6.5, 3],
    'wrook': [7.3, 4],
    'wqueen': [9, 5],
    'wking': [5000, 6],

    'bpawn': [2, -1],
    'bknight': [5, -2],
    'bbishop': [6.5, -3],
    'brook': [7.3, -4],
    'bqueen': [9, -5],
    'bking': [5000, -6]
}

board = [
    [-4, -2, -3, -5, -6, -3, -2, -4],
    [-1, -1, -1, -1, -1, -1, -1, -1],
    [ 0,  0,  0,  0,  0,  0,  0,  0],
    [ 0,  0,  0,  0,  0,  0,  0,  0],
    [ 0,  0,  0,  0,  0,  0,  0,  0],
    [ 0,  0,  0,  0,  0,  0,  0,  0],
    [ 1,  1,  1,  1,  1,  1,  1,  1],
    [ 4,  2,  3,  5,  6,  3,  2,  4]
]

square_size = 70
offset_x = 120
offset_y = 20

font = pygame.font.SysFont("dejavusans", 48)

selected = None

symbols = {
    1: "♙", 2: "♘", 3: "♗", 4: "♖", 5: "♕", 6: "♔",
    -1: "♟", -2: "♞", -3: "♝", -4: "♜", -5: "♛", -6: "♚"
}

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            col = (x - offset_x) // square_size
            row = (y - offset_y) // square_size

            if 0 <= row < 8 and 0 <= col < 8:
                if selected is None:
                    if board[row][col] != 0:
                        selected = (row, col)
                else:
                    sr, sc = selected
                    board[row][col] = board[sr][sc]
                    board[sr][sc] = 0
                    selected = None

    screen.fill((35, 35, 35))

    for row in range(8):
        for col in range(8):
            x = offset_x + col * square_size
            y = offset_y + row * square_size

            color = (240, 217, 181) if (row + col) % 2 == 0 else (181, 136, 99)

            pygame.draw.rect(screen, color, (x, y, square_size, square_size))

            if selected == (row, col):
                pygame.draw.rect(screen, (100, 180, 100), (x, y, square_size, square_size), 4)

            piece = board[row][col]

            if piece != 0:
                text = font.render(symbols[piece], True, (255, 255, 255) if piece > 0 else (20, 20, 20))
                rect = text.get_rect(center=(x + square_size // 2, y + square_size // 2))
                screen.blit(text, rect)

    pygame.display.flip()

pygame.quit()