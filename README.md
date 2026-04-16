# Play Hashiwokakero

A python implementation of the game Hashiwokakero using the pygame package.

![png](/doc/example.png)

## How to run the game

- Make sure you have installed [python](https://www.python.org/) and the required package [pygame](https://www.pygame.org/news).
- Run the game with `python play.py`. 
- You have the option to choose between levels (1, 2 or 3) and between puzzles (0, 1, ... , 9). For this, just run e.g. `python play.py --level 3 --puzzle 8`.

## How to play the game

- Build up to two bridges connecting the nodes. Each node needs a given number of bridges connecting it to the others. The colors tell you if the node has the right number of bridges (green) or not (yellow).
- Bridges are not allowed to cross each other.
- All nodes have to be connected in the end. If you end up with two (or more) separated clusters, you have to rearrange bridges until everthing is connected as one cluster.