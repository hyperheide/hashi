import json
from hashi.hashigraph import HashiGraph

gamepath = 'testfiles/crossing-bridges/game_instance.json'
commandspath = 'testfiles/crossing-bridges/commands.json' 

with open(gamepath, 'r') as file:
    gamedata = json.load(file)
    gamefield = gamedata['gamefield']
    graph = HashiGraph(gamefield)
    print('initial state')
    print('nodes: ', graph.nodes)
    print('edges: ', graph.edges)

with open(commandspath, 'r') as cfile:
    commands = json.load(cfile)
    print('adding bridges ...')
    for edge in commands:
        edge = (tuple(edge[0]), tuple(edge[1]))
        if graph.add_bridge(edge):
            print('added bridge on edge ', edge)
        else: 
            print('could not add bridge on edge ', edge)
    
    print('final state:')
    print(graph.bridges)

    print('checking the node degrees ...')
    print(graph.check_degrees())

    print('traversing the bridges ...')
    print(graph.is_connected())

    print('checking solution ...')
    print(graph.check_solution())