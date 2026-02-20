from lib.line import Line
from lib.point import Point
from lib.window import Window


class Cell:
    def __init__(
        self,
        window: Window = None,
    ):
        self.__win = window
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        self.visited = False

    def draw(self, x1: int, y1: int, x2: int, y2: int):
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2
        if not self.__win:
            return
        left_color = "black" if self.has_left_wall else "white"
        self.__win.draw_line(
            Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2)), left_color
        )
        right_color = "black" if self.has_right_wall else "white"
        self.__win.draw_line(
            Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2)), right_color
        )
        top_color = "black" if self.has_top_wall else "white"
        self.__win.draw_line(
            Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1)), top_color
        )
        bottom_color = "black" if self.has_bottom_wall else "white"
        self.__win.draw_line(
            Line(Point(self.__x1, self.__y2), Point(self.__x2, self.__y2)), bottom_color
        )

    def draw_move(self, to_cell, undo=False):
        if undo:
            color = "gray"
        else:
            color = "red"
        x1 = (self.__x1 + self.__x2) / 2
        y1 = (self.__y1 + self.__y2) / 2
        x2 = (to_cell._Cell__x1 + to_cell._Cell__x2) / 2
        y2 = (to_cell._Cell__y1 + to_cell._Cell__y2) / 2
        if self.__win:
            self.__win.draw_line(Line(Point(x1, y1), Point(x2, y2)), color)
