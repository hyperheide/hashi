import pygame
from hashi.sprites import Node, Edge

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((500, 500))
screen.fill(WHITE)

(x, y) = screen.get_rect().center
node = Node(x, y, '3')
(s, t) = x - 50, y + 50
node2 = Node(s, t, '1')
node2.switch_to_state(1)
nodes = pygame.sprite.Group(node, node2)


edge = Edge((x, y), (s, t))
edges = pygame.sprite.Group(edge)
edge.switch_to_state(2)



running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False
            
    screen.fill(WHITE)
    edges.draw(screen)
    nodes.draw(screen)
    for event in events:
        if event.type == pygame.MOUSEBUTTONUP:
            for edge in edges:
                if edge.is_clicked(event.pos):
                    print('edge was clicked.')
    pygame.display.update()
    
