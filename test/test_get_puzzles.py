from generator.get_puzzles import *

for i in range(1, 4):
    gameid = get_latest_gameid(i)
    print(gameid)
    print(get_puzzle(gameid))