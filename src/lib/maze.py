import random

from lib.cell import Cell
from lib.window import Window


class Maze:
    def __init__(
        self,
        x1: int,
        y1: int,
        num_rows: int,
        num_cols: int,
        cell_size_x: int,
        cell_size_y: int,
        win: Window = None,
        seed=None,
    ):
        self.x1 = x1
        self.y1 = y1
        self.num_rows = num_rows
        self.num_cols = num_cols
        self.cell_size_x = cell_size_x
        self.cell_size_y = cell_size_y
        self.__win = win
        self.__cells: list[list[Cell]] = []
        if seed:
            random.seed(seed)

        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()

    def __create_cells(self):
        for col in range(self.num_cols):
            self.__cells.append([])
            for row in range(self.num_rows):
                self.__cells[col].append(Cell(self.__win))
                self.__draw_cell(col, row)

    def __draw_cell(self, col: int, row: int):
        self.__cells[col][row].draw(
            self.x1 + col * self.cell_size_x,
            self.y1 + row * self.cell_size_y,
            self.x1 + self.cell_size_x + col * self.cell_size_x,
            self.y1 + self.cell_size_y + row * self.cell_size_y,
        )
        self.__animate()

    def __animate(self):
        if self.__win:
            self.__win.redraw()

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[self.num_cols - 1][self.num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.num_cols - 1, self.num_rows - 1)

    def __break_walls_r(self, i, j):
        self.__cells[i][j].visited = True
        while True:
            to_visit = []
            if j - 1 > -1:  # top
                if not self.__cells[i][j - 1].visited:
                    to_visit.append((i, j - 1))
            if i + 1 < self.num_cols:  # right
                if not self.__cells[i + 1][j].visited:
                    to_visit.append((i + 1, j))
            if j + 1 < self.num_rows:  # bottom
                if not self.__cells[i][j + 1].visited:
                    to_visit.append((i, j + 1))
            if i - 1 > -1:  # left
                if not self.__cells[i - 1][j].visited:
                    to_visit.append((i - 1, j))
            if len(to_visit) == 0:
                self.__draw_cell(i, j)
                return
            direction = random.randrange(len(to_visit))
            if to_visit[direction][0] > i:
                self.__cells[i][j].has_right_wall = False
                self.__cells[i + 1][j].has_left_wall = False
            elif to_visit[direction][0] < i:
                self.__cells[i][j].has_left_wall = False
                self.__cells[i - 1][j].has_right_wall = False
            elif to_visit[direction][1] > j:
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[i][j + 1].has_top_wall = False
            elif to_visit[direction][1] < j:
                self.__cells[i][j].has_top_wall = False
                self.__cells[i][j - 1].has_bottom_wall = False
            self.__draw_cell(i, j)
            self.__draw_cell(to_visit[direction][0], to_visit[direction][1])
            self.__break_walls_r(to_visit[direction][0], to_visit[direction][1])

    def __reset_cells_visited(self):
        for i in range(self.num_cols):
            for j in range(self.num_rows):
                self.__cells[i][j].visited = False

    def _solver_r(self, i, j) -> bool:
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.num_cols - 1 and j == self.num_rows - 1:
            return True
        if j - 1 > -1:  # top
            if (
                not self.__cells[i][j].has_top_wall
                and not self.__cells[i][j - 1].visited
            ):
                self.__cells[i][j].draw_move(self.__cells[i][j - 1])
                if self._solver_r(i, j - 1):
                    return True
                self.__cells[i][j].draw_move(self.__cells[i][j - 1], True)
        if i + 1 < self.num_cols:  # right
            if (
                not self.__cells[i][j].has_right_wall
                and not self.__cells[i + 1][j].visited
            ):
                self.__cells[i][j].draw_move(self.__cells[i + 1][j])
                if self._solver_r(i + 1, j):
                    return True
                self.__cells[i][j].draw_move(self.__cells[i + 1][j], True)
        if j + 1 < self.num_rows:  # bottom
            if (
                not self.__cells[i][j].has_bottom_wall
                and not self.__cells[i][j + 1].visited
            ):
                self.__cells[i][j].draw_move(self.__cells[i][j + 1])
                if self._solver_r(i, j + 1):
                    return True
                self.__cells[i][j].draw_move(self.__cells[i][j + 1], True)
        if i - 1 > -1:  # left
            if (
                not self.__cells[i][j].has_left_wall
                and not self.__cells[i - 1][j].visited
            ):
                self.__cells[i][j].draw_move(self.__cells[i - 1][j])
                if self._solver_r(i - 1, j):
                    return True
                self.__cells[i][j].draw_move(self.__cells[i - 1][j], True)
        return False

    def solve(self) -> bool:
        return self._solver_r(0, 0)
