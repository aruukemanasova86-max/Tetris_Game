import random
import pygame

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 200, 400
CELL_SIZE = 20
COLUMNS, ROWS = SCREEN_WIDTH // CELL_SIZE, SCREEN_HEIGHT // CELL_SIZE
FPS = 10

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
COLORS = [
    (255, 0, 0),      # red
    (0, 255, 0),      # green
    (0, 0, 255),      # blue
    (255, 255, 0),    # yellow
    (0, 255, 255),    # cyan
    (255, 0, 255),    # magenta
    (128, 0, 128),    # violet
]

SHAPES = [
    [[1, 1, 1], [0, 1, 0]],  # T form
    [[1, 1], [1, 1]],        # O form
    [[1, 1, 1, 1]],          # I form
    [[0, 1, 1], [1, 1, 0]],  # S form
    [[1, 1, 0], [0, 1, 1]],  # Z form
]

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("DevCircuit Tetris")


def draw_grid():
    for x in range(COLUMNS):
        for y in range(ROWS):
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, WHITE, rect, 1)


def check_collision(grid, shape, offset):
    ox, oy = offset
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell and (
                x + ox < 0
                or x + ox >= COLUMNS
                or y + oy >= ROWS
                or grid[y + oy][x + ox]
            ):
                return True
    return False


def merge_shape(grid, shape, offset, color):
    ox, oy = offset
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                grid[y + oy][x + ox] = color


def clear_lines(grid):
    return [row for row in grid if any(cell == 0 for cell in row)] + [
        [0] * COLUMNS for _ in range(ROWS - len(grid))
    ]


def main():
    clock = pygame.time.Clock()
    grid = [[0] * COLUMNS for _ in range(ROWS)]
    current_shape = random.choice(SHAPES)
    current_color = random.choice(COLORS)
    shape_pos = [COLUMNS // 2 - len(current_shape[0]) // 2, 0]

    running = True
    while running:
        screen.fill(BLACK)
        draw_grid()

        for y, row in enumerate(grid):
            for x, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(
                        screen, cell, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                    )

        for y, row in enumerate(current_shape):
            for x, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(
                        screen,
                        current_color,
                        (
                            (shape_pos[0] + x) * CELL_SIZE,
                            (shape_pos[1] + y) * CELL_SIZE,
                            CELL_SIZE,
                            CELL_SIZE,
                        ),
                    )

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    shape_pos[0] -= 1
                    if check_collision(grid, current_shape, shape_pos):
                        shape_pos[0] += 1
                elif event.key == pygame.K_RIGHT:
                    shape_pos[0] += 1
                    if check_collision(grid, current_shape, shape_pos):
                        shape_pos[0] -= 1
                elif event.key == pygame.K_DOWN:
                    shape_pos[1] += 1
                    if check_collision(grid, current_shape, shape_pos):
                        shape_pos[1] -= 1
                elif event.key == pygame.K_UP:
                    current_shape = [list(row) for row in zip(*current_shape[::-1])]
                    if check_collision(grid, current_shape, shape_pos):
                        current_shape = [list(row) for row in zip(*current_shape)][::-1]

        shape_pos[1] += 1
        if check_collision(grid, current_shape, shape_pos):
            shape_pos[1] -= 1
            merge_shape(grid, current_shape, shape_pos, current_color)
            grid = clear_lines(grid)
            current_shape = random.choice(SHAPES)
            current_color = random.choice(COLORS)
            shape_pos = [COLUMNS // 2 - len(current_shape[0]) // 2, 0]
            if check_collision(grid, current_shape, shape_pos):
                print("Game Over!")
                running = False

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()

