# Author:  Martin McBride
# Created: 2022-11-30
# Copyright (C) 2022, Martin McBride
# License: MIT

from dataclasses import dataclass
import numpy as np

import cairo
from generativepy.drawing import BUTT

from generativepy.color import Color

from generativepy.geometry import FillParameters, StrokeParameters

class TableLayout():
    """
    Table layout can be used to layout other elements in a grid, without drawing the table. Doesn't require a ctx.
    """

    def __init__(self, position):
        """
        Initialise the table layout.

        Args:
            position: (number, number) - The (x, y) position of the top left corner of the table

        Returns:
            self
        """
        self.position = position
        self.rows = [100]
        self.cols = [100]
        self.row_pos = [0, 100]
        self.col_pos = [0, 100]

    def of_rows_cols(self, rows, cols):
        """
        Set the size and number of rows and columns

        Args:
            rows: list of numbers - A list of the height of each row in user space units. The length of the list controls the number of rows.
            cols: list of numbers - A list of the width of each column in user space units. The length of the list controls the number of columns.

        Returns:
            self
        """
        pass

    def get(self, row, col):
        """
        Get the position of the centre of cell (row, col)

        Args:
            row: int - Row number.
            col: int - Column number.

        Returns:
            (x, y) position of the centre of the cell.
        """
        pass

@dataclass
class TableAppearance:
    '''
    Parameters that control the appearance of the table.
    '''
    background = FillParameters(Color(1))
    lines = StrokeParameters(Color(0), line_width=2, cap=BUTT)

class Table:
    '''
    Draw a table.

    A table has rows and columns with customisable width and height. The table can return the coordinates of the centre
    point of any cell, allowing text or other items to be positioned there.
    '''

    def __init__(self, ctx, position):
        """
        Initialise the table layout.

        Args:
            position: (number, number) - The (x, y) position of the top left corner of the table
            ctx: Pycairo drawing context - The context to draw on.

        Returns:
            self
        """
        self.ctx = ctx
        self.appearance = TableAppearance()
        self.table_layout = TableLayout(position)

    def of_rows_cols(self, rows, cols):
        """
        Set the size and number of rows and columns

        Args:
            rows: list of numbers - A list of the height of each row in user space units. The length of the list controls the number of rows.
            cols: list of numbers - A list of the width of each column in user space units. The length of the list controls the number of columns.

        Returns:
            self
        """
        pass

    def background(self, pattern):
        '''
        Sets the entire table background

        Args:
            `pattern`: the fill `Pattern` or `Color` to use.

        Returns:
            self
        '''
        pass

    def linestyle(self, pattern=Color(0), line_width=None, dash=None, cap=None, join=None, miter_limit=None):
        '''
        Sets the line style of the whole table

        Args:
            pattern:  the fill Pattern or Color to use for the outline, None for default
            line_width: width of stroke line. None for default
            dash: sequence, dash patter of line. None for default
            cap: line end style, None for default.
            join: line join style, None for default.
            miter_limit: mitre limit, number, None for default

        Returns:
            self
        '''
        pass

    def draw(self):
        '''
        Draw the table on the supplied context. This only draws the table itself. The contents must be drawn separately.
        '''
        pass

    def get(self, row, col):
        """
        Get the position of the centre of cell (row, col)

        Args:
            row: int - Row number.
            col: int - Column number.

        Returns:
            (x, y) position of the centre of the cell.
        """
        pass
