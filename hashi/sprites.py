import pygame
from pygame.math import Vector2
import pygame.gfxdraw
from math import sqrt

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
GRAY = (128, 128, 128)
BLUE = (0, 0, 255)
LIGHTGRAY = (200, 200, 200)
LIGHTERGRAY = (230, 230, 230)
BACKGROUND_COLOR = WHITE + (0,)


pygame.font.init()



class Node(pygame.sprite.Sprite):
    # Positions x, y for locating the node on another surface, i.e. the game screen.
    # The attribute image is another surface object where we can draw the shape of the sprite
    # Draw a circle that is centered on the image .
    # Three states: 0, 1, 2 are represented by different colors
    # Switching between states is implemented here.
    # (The states indicate whether the node has no incident edges, 
    # the wrong or the correct number of incident edges.
    # But this is decided by the HashiGraph)
    COLOR = [LIGHTGRAY, YELLOW, GREEN]
    SIZE = (40, 40)
    RADIUS = 18
    FONTSIZE = 30
    FONT = pygame.font.Font(pygame.font.get_default_font(), FONTSIZE)

    def __init__(self, x, y, label, id):
        super().__init__()
        self.image = pygame.Surface(Node.SIZE, pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = x, y
        self.id = id

        
        self.label = label
        self.text = Node.FONT.render(label, False, BLACK)
        
        self.state = 0
        self.color = Node.COLOR[self.state]
        
        
        self.redraw()
        
        
    def update(self):
        return
        

    def redraw(self):
        self.image.fill(BACKGROUND_COLOR)
        pygame.draw.circle(self.image, self.color, self.image.get_rect().center, Node.RADIUS)
        pygame.draw.circle(self.image, BLACK, self.image.get_rect().center, Node.RADIUS, width=2)
        # cx, cy = self.image.get_rect().center
        # pygame.gfxdraw.filled_circle(self.image, cx, cy, Node.RADIUS, self.color)
        # pygame.gfxdraw.aacircle(self.image, cx, cy, Node.RADIUS, BLACK)
        # pygame.gfxdraw.aacircle(self.image, cx, cy, Node.RADIUS - 1, BLACK)
        # pygame.gfxdraw.aacircle(self.image, cx, cy, Node.RADIUS + 1, BLACK)
        
        tx, ty = self.text.get_size()
        ix, iy = self.image.get_rect().size
        text_anchor = (ix - tx) // 2, (iy - ty) // 2
        self.image.blit(self.text, text_anchor)

    def switch_to_state(self, newstate):
        self.state = newstate
        self.color = Node.COLOR[self.state]

        #it is probably better to call all drawing methods from HashiGUI
        #note that drawing has to be coordinated such that edges are not on top of nodes
        #self.draw()

    
class Edge(pygame.sprite.Sprite):

    TRANSPARENCY = 200
    WIDTH = 10
    COLOR = LIGHTERGRAY + (TRANSPARENCY,)
    BRIDGE_COLOR = BLUE
    BRIDGE_WIDTH = WIDTH // 3
    

    def __init__(self, v, w, id):
        super().__init__()
        left, right = min(v[0], w[0]) - Edge.WIDTH // 2 - 2, max(v[0], w[0]) + Edge.WIDTH // 2 + 2
        top, bottom = min(v[1], w[1]) - Edge.WIDTH // 2 - 2, max(v[1], w[1]) + Edge.WIDTH // 2 + 2
        self.rect = pygame.Rect(left, top, right - left, bottom - top)
        self.image = pygame.Surface((right - left, bottom - top), pygame.SRCALPHA)
        
        self.v = v[0] - self.rect.x, v[1] - self.rect.y
        self.w = w[0] - self.rect.x, w[1] - self.rect.y

        self.state = 0
        self.id = id

        # for drawing two bridges on one edge we need two anchor points for both v and w
        # the coordinates of the anchor points depend on the orientation of the edge
        self.v_anchors, self.w_anchors = self.find_anchors()

        self.redraw()

    def redraw(self):
        self.image.fill(BACKGROUND_COLOR)
        # draw the edge
        self.line = pygame.draw.line(self.image, Edge.COLOR, self.v, self.w, Edge.WIDTH)

        # draw the bridge(s)
        if self.state == 1:
            pygame.draw.line(self.image, Edge.BRIDGE_COLOR, self.v, self.w, Edge.BRIDGE_WIDTH)
        if self.state == 2:
            pygame.draw.line(self.image, Edge.BRIDGE_COLOR, self.v_anchors[0], self.w_anchors[0], Edge.BRIDGE_WIDTH)
            pygame.draw.line(self.image, Edge.BRIDGE_COLOR, self.v_anchors[1], self.w_anchors[1], Edge.BRIDGE_WIDTH)


    def update(self):
        return

    def is_clicked(self, global_pos):
        px, py = global_pos[0] - self.rect.x, global_pos[1] - self.rect.y
        vx, vy = self.v
        wx, wy = self.w
        dx = wx - vx
        dy = wy - vy

        length_sq = dx*dx + dy*dy
        if length_sq == 0:
            return False

        # we project the point p = (px, py) to the line between v and w
        # the projection of p will be given by
        # p_t = v + t*(w - v)   
        # satisfying that p - p_t is orthogonal to w - v
        t = ((px - vx)*dx + (py - vy)*dy) / length_sq
        # if t is not between 0 and 1 then we set it to 0 if t < 0 or 1 if t > 1
        # the minimal distance between p and our line will 
        # then be given by dist(p - v) or dist(p - w)
        t = max(0, min(1, t))

        # point on the line that is closest to p
        ptx = vx + t * dx
        pty = vy + t * dy

        # if the distance of p and p_t is small enough then the edge is clicked
        dist_sq = (px - ptx)**2 + (py - pty)**2
        return dist_sq <= (Edge.WIDTH / 2)**2
        

    def find_anchors(self):
        v = Vector2(self.v)
        w = Vector2(self.w)
        u = w - v
        n = u.rotate(-90)
        
        offset = self.BRIDGE_WIDTH / 2 + 2
        n.scale_to_length(offset)
        v_anchor = [v + n, v - n]
        w_anchor = [w + n, w - n]
        return v_anchor, w_anchor
    

    def print_info(self):
        v = Vector2(self.v)
        w = Vector2(self.w)
        u = w - v
        n = u.rotate(-90)
        
        
        offset = self.BRIDGE_WIDTH / 2 + 2
        n.scale_to_length(offset)
        print(v)
        print(v + n)
        print(v - n)
        v_anchor = [v + n, v - n]
        w_anchor = [w + n, w - n]
        return v_anchor, w_anchor

        

    def switch_to_state(self, new_state):
        self.state = new_state
        
        #it is probably better to call all drawing methods from HashiGUI
        #note that drawing has to be coordinated such that edges are not on top of nodes
        #self.draw()

    
        

        

    

        
    
