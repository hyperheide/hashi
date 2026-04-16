import pygame
from hashi.geometry import TriangularGrid

BLACK = (0, 0, 0)
grid_color = BLACK
WHITE = (255, 255, 255)
RED = (255, 0, 0)

pygame.init()
screen = pygame.display.set_mode((500,500))
screen.fill(WHITE)

A = (0, 0)
B = (2, 4)
unit = 40
grid = TriangularGrid(A, B, unit)
points = grid.get_node_positions()
edges = grid.get_edge_positions()

for (v, w) in edges:
    pygame.draw.line(screen, grid_color, v, w)

    
for (x, y) in points:
    pygame.draw.circle(screen, RED, (x, y), 5)



running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update()