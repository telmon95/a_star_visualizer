# main.py

import pygame
from node import Node
from algorithms import a_star
from settings import *

pygame.init()
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("A* Pathfinding Visualizer — 2 Player Mode")

font = pygame.font.SysFont("Arial", 16)

def make_grid():
    return [[Node(i, j) for j in range(ROWS)] for i in range(ROWS)]

def draw_grid(win):
    for i in range(ROWS):
        pygame.draw.line(win, GREY, (0, i * GAP), (WIDTH, i * GAP))
        for j in range(ROWS):
            pygame.draw.line(win, GREY, (j * GAP, 0), (j * GAP, WIDTH))

def draw_instructions(win):
    instructions = [
        "Player 1 (🟠): Left click to set START",
        "Player 2 (🔵): Left click to set END",
        "Left click: Draw walls",
        "Right click: Erase",
        "SPACE: Run pathfinding",
        "C: Clear the board"
    ]
    for i, line in enumerate(instructions):
        text = font.render(line, True, TEXT_COLOR)
        win.blit(text, (10, WIDTH + 5 + i * 16))

def draw(win, grid):
    win.fill(WHITE)
    for row in grid:
        for node in row:
            node.draw(win)
    draw_grid(win)
    draw_instructions(win)
    pygame.display.update()

def get_clicked_pos(pos):
    y, x = pos
    row = y // GAP
    col = x // GAP
    return row, col

def main(win):
    grid = make_grid()
    start = None
    end = None
    drawing = False
    erasing = False
    run = True

    while run:
        draw(win, grid)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if pos[1] > WIDTH:
                    continue
                row, col = get_clicked_pos(pos)
                node = grid[row][col]

                if event.button == 1:  # Left Click
                    drawing = True
                    if not start and node != end:
                        start = node
                        start.make_start()
                    elif not end and node != start:
                        end = node
                        end.make_end()
                    elif node != start and node != end:
                        node.make_barrier()

                elif event.button == 3:  # Right Click
                    erasing = True
                    if node == start:
                        start = None
                    elif node == end:
                        end = None
                    node.reset()

            if event.type == pygame.MOUSEBUTTONUP:
                drawing = False
                erasing = False

            if event.type == pygame.MOUSEMOTION:
                pos = pygame.mouse.get_pos()
                if pos[1] >= WIDTH:
                    continue
                row, col = get_clicked_pos(pos)
                node = grid[row][col]

                if drawing and node != start and node != end:
                    node.make_barrier()
                elif erasing and node != start and node != end:
                    node.reset()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and start and end:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                    a_star(lambda: draw(win, grid), grid, start, end)

                if event.key == pygame.K_c:
                    start = None
                    end = None
                    grid = make_grid()

    pygame.quit()

if __name__ == '__main__':
    main(WIN)
