from argparse import ArgumentParser
from hashi.hashigraph import HashiGraph
from hashi.gui import HashiGUI
import json


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--level", type=int, choices=[1, 2, 3], default=1)
    parser.add_argument("--puzzle", type=int, choices = list(range(10)), default=0)
    args = parser.parse_args()
    level = args.level
    path = '/'.join(['lib',  'level' + str(level), str(args.puzzle)])
    file = open(path , "r", encoding="utf-8")
    board = json.load(file)
    graph = HashiGraph(board)
    gui = HashiGUI(graph)
    gui.run()

