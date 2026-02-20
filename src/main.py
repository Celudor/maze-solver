from lib.maze import Maze
from lib.window import Window


def main():
    win = Window(800, 600)

    maze = Maze(5, 5, 25, 35, 20, 20, win)
    maze.solve()

    win.wait_for_close()


main()
