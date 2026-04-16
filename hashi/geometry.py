from math import sqrt

class TriangularGrid:

    def __init__(self, nodelist, unit=10, offset = 20):
        self.unit = unit
        self.h = sqrt(3)/2 * self.unit
        self.offset = offset
        self.xmin = min([node[0] for node in nodelist]) 
        self.xmax = max([node[0] for node in nodelist]) 
        self.ymin = min([node[1] for node in nodelist]) 
        self.ymax = max([node[1] for node in nodelist]) 
        self.nodes, self.edges = self.init_abstract_grid()
        self.active_nodes = nodelist
        self.x_shift = - (self.xmin*self.unit - self.ymax*self.unit/2)
        
    
    def init_abstract_grid(self):
        nodes_nested = [[(x, y) for x  in range(self.xmin, self.xmax + 1)] for y in range(self.ymin, self.ymax + 1)]
        nodes = [el for line in nodes_nested for el in line]
        edges = []

        # horizontal edges
        for line in nodes_nested:
            for (x, y) in line[:-1]:
                edges.append(((x, y), (x+1, y)))
        # /-shaped vertical edges
        for line in nodes_nested[:-1]:
            for (x, y) in line:
                edges.append(((x, y), (x, y+1)))
        # \-shaped diagonal edges
        for line in nodes_nested[:-1]:
            for (x, y) in line[:-1]:
                edges.append(((x, y), (x+1, y+1)))


        return nodes, edges


    def get_node_positions(self):

        return [self.position(x, y) for (x, y) in self.nodes]
    
    
    def get_edge_positions(self):

        return [(self.position(v[0], v[1]), self.position(w[0], w[1])) for (v, w) in self.edges]

    
        

    def position(self, x, y):
        x_coord = self.x_shift + x*self.unit - y*self.unit/2 + self.offset
        y_coord = y*self.h + self.offset
        return x_coord, y_coord 
         
    
    def get_node_from_position(self, x, y):
        return

    def find_display_size(self):
        positions = self.get_node_positions()
        width = max(pos[0] for pos in positions) + self.offset
        height = max(pos[1] for pos in positions) + self.offset
        return width, height
        


class TriangularIntersectionRule:

    def __init__(self):
        self.blocked_coordinates = set()
        return
    
    def traversed_coordinates(self, edge):
        v, w = edge
        if not(v[0] <= w[0] and v[1] <= w[1]):
            v, w = w, v

        vi, vj = v
        wi, wj = w

        traversed = []

        # horizontal edges
        if vj == wj:
            traversed = [(k, vj) for k in range(vi + 1, wi)]
        # /-shaped vertical edges
        if vi == wi:
            traversed = [(vi, k) for k in range(vj + 1, wj)]
        # \-shaped diagonal edges
        if wi - vi == wj - vj:
            traversed = [(vi + k, vj + k) for k in range(1, wi - vi)]
        
        return set(traversed)

    
    def add_bridge(self, edge):
        self.blocked_coordinates.update(self.traversed_coordinates(edge))

    def remove_bridge(self, edge):
        self.blocked_coordinates.difference_update(self.traversed_coordinates(edge))

    def bridge_valid(self, e):
        return len(self.traversed_coordinates(e) & self.blocked_coordinates) == 0
    