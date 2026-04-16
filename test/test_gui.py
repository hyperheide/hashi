from hashi.gui import HashiGUI
import json
from hashi.hashigraph import HashiGraph

gamepath = 'testfiles/legit/game_instance.json'
commandspath = 'testfiles/legit/commands.json' 

with open(gamepath, 'r') as file:
    gamedata = json.load(file)
    gamefield = gamedata['gamefield']
    graph = HashiGraph(gamefield)
    gui = HashiGUI(graph)
    gui.run()