from hashi.sprites import Node, Edge
from hashi.geometry import TriangularGrid

import pygame

'''
organize communication between all the parts. 
event handling is part of the GUI
GUI:
- background geometry
- sprites
- event handling
'''

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRID_COLOR = (200, 200, 200)

class HashiGUI:

    def __init__(self, graph):
        self.graph = graph
        self.solved = False
        self.side_length = 80
        self.grid = TriangularGrid(self.graph.get_nodes(), self.side_length, 1.5 * Node.RADIUS)

        # Create SPRITES: Nodes and Edges 
        # For communication from the graph to the sprites we use node_dict, edge_dict.
        # For communication from the sprite to the graph we use the sprite attribute sprite.id.
        # sprite.id corresponds to the name of the node or edge in the graph.
        # node_group adn edge_group allows to draw and update all sprites in the gui.
        self.node_dict, self.node_group = self.make_nodes()
        self.edge_dict, self.edge_group = self.make_edges()


        # Calculate grid size
        grid_width, grid_height = self.grid.find_display_size()


        # Prepare text box for the win
        fontsize = 30
        text = 'PUZZLE SOLVED. Congratulations.'
        self.text = pygame.font.Font(pygame.font.get_default_font(), fontsize).render(text, False, BLACK)
        text_width, text_height = self.text.get_size()
        self.text_anchor = 0, grid_height
        
        
        # Calculate screen size
        width = max(grid_width, text_width)
        height = grid_height + text_height
        

        # GAME & SCREEN
        # initialize pygame and screen
        pygame.init()
        self.screen = pygame.display.set_mode(( width,  height ))
        # draw screen
        self.draw_screen()
        

    def run(self):
        running = True
        while running:

            self.draw_screen()

            events = pygame.event.get()
            
            # leave the game
            for event in events:
                if event.type == pygame.QUIT:
                    running = False
                    

            # building bridges
            for event in events:
                if event.type == pygame.MOUSEBUTTONUP:
                    for edge_obj in self.edge_group.sprites():
                        if edge_obj.is_clicked(event.pos):
                            edge = edge_obj.id
                            # edge_obj.print_info()

                            # update the state of the edge in the graph 
                            self.graph.add_bridge(edge)
                            # note that this might have not affected the graph at all
                            # (if it was not possible to add a bridge)
                            
                            # update the state of the edge in the GUI
                            new_state = self.graph.get_edge_state(edge)
                            edge_obj.switch_to_state(new_state)
                            edge_obj.redraw()

                            # update the state of the incident nodes in the GUI
                            for node in edge: # edge is a tuple (v, w)
                                new_state = self.graph.get_node_state(node)
                                node_obj = self.node_dict[node]
                                node_obj.switch_to_state(new_state)
                                node_obj.redraw()

                            # check in an clever incremental way whether we have a solution
                            if self.graph.check_degrees_local(edge):
                                if self.graph.check_degrees():
                                    if self.graph.is_connected():
                                        self.solved = True
                                        #print("CONGRATS. YOU SOLVED THE PUZZLE. YOU'RE A GENIUS. AND SO HANDSOME.")

            pygame.display.update()
    
        
    def make_nodes(self):

        node_group = pygame.sprite.Group()
        node_dict = {}
        for (v, deg) in self.graph.get_nodes_with_degrees():
            i, j = v
            # to initiate the sprites we need the position on the GUI
            x, y = self.grid.position(i, j)
            node = Node(x, y, str(deg), (i, j))
            node_dict[(i, j)] = node
            node_group.add(node)
        return node_dict, node_group
    

    def make_edges(self):

        edge_group = pygame.sprite.Group()
        edge_dict = {}
        for (v, w) in self.graph.get_edges():
            vx, vy = self.grid.position(v[0], v[1])
            wx, wy = self.grid.position(w[0], w[1])
            edge = Edge((vx, vy), (wx, wy), (v, w))
            edge_dict[(v, w)] = edge
            edge_group.add(edge)
        return edge_dict, edge_group


    

    def draw_screen(self):

        # draw background and grid
        self.screen.fill(WHITE)
        for (v, w) in self.grid.get_edge_positions():
            pygame.draw.aaline(self.screen, GRID_COLOR, v, w)
        
        # draw sprites
        self.edge_group.draw(self.screen)
        self.node_group.draw(self.screen)
        
        # draw textbox if puzzle is solved
        if self.solved:
            self.screen.blit(self.text, self.text_anchor)

