from hashi.geometry import TriangularIntersectionRule


class HashiGraph:

    def __init__(self, gamefield):
        self.nodes = [tuple(node[:-1])  for node in gamefield['nodes']] 
        self.max_degrees = {tuple(node[:-1]): node[-1] for node in gamefield['nodes']}
        self.edges = [(tuple(v), tuple(w)) for v, w in gamefield['edges']]
        self.bridges = {edge: 0 for edge in self.edges}
        # in general we assume that max_bridges is at least 1
        self.max_bridges = 2
        self.rule = TriangularIntersectionRule()
        # rule provides the methods rule.add_bride(edge), rule.remove_bridge(edge), rule.bridge_valid(edge)
        

    def add_bridge(self, edge):
        (v, w) = edge

        # check if the edge exists in the graph
        if not (v, w) in self.edges and not (w, v) in self.edges:
            raise ValueError('Edge input is not valid.')
        
        # add bridge if possible
        else:
            if not (v, w) in self.edges:
                edge = (w, v)

            # We only check the rule (about intersecting bridges) 
            # when building the first bridge
            # We always assume that we can build at least one bridge.
            if self.bridges[edge] == 0:
                if self.rule.bridge_valid(edge):               
                    self.rule.add_bridge(edge)
                    self.bridges[edge] += 1
                    return True
                
            # Building on top of an existing bridge
            # includes that when exceeding that max number of bridges
            # we destroy all existing bridges instead
            else:
                if self.bridges[edge] < self.max_bridges:                
                    self.rule.add_bridge(edge)
                    self.bridges[edge] += 1
                    return True
                else:
                    self.reset_bridges(edge)
            
            return False
        

    def reset_bridges(self, edge):
        self.bridges[edge] = 0
        self.rule.remove_bridge(edge)


    def get_edge_state(self, edge):
        return self.bridges[edge]


    def incident_edges(self, node):
        out = []
        for (v, w) in self.edges: 
            if v == node or w == node:
                out.append((v,w))
        return out
    
    
    def connected_nodes(self, node):
        out = []
        for (v, w) in self.edges: 
            if self.bridges[(v, w)] > 0:
                if v == node:
                    out.append(w)
                if w == node:
                    out.append(v)
        return out


    def get_degree(self, node):
        out = 0
        for edge in self.incident_edges(node):
            out += self.bridges[edge]
        return out


    def get_node_state(self, node):
        degree = self.get_degree(node)
        max_degree = self.max_degrees[node]
        if degree == 0:
            return 0
        if degree == max_degree:
            return 2
        return 1
        
        

    def check_degrees_local(self, edge):
        for node in edge:
            if self.get_degree(node) != self.max_degrees[node]:
                return False
        return True


    def check_degrees(self):
        for node in self.nodes:
            if self.get_degree(node) != self.max_degrees[node]:
                return False
        return True


    def is_connected(self):
        stack = []
        examined_nodes = []
        start = self.nodes[0]
        stack.append(start)
        
        while stack:
            v = stack.pop()
            for w in self.connected_nodes(v):
                if not w in examined_nodes and not w in stack:
                    stack.append(w)
            examined_nodes.append(v)
            
        
        if set(examined_nodes) == set(self.nodes):
            return True
        
        return False
                


    def check_solution(self):
        if not self.check_degrees():
            return False
        if not self.is_connected():
            return False
        return True


    def get_nodes(self):
        return [node for node in self.nodes]
    

    def get_nodes_with_degrees(self):
        return list(self.max_degrees.items())


    def get_edges(self):
        return [edge for edge in self.edges]