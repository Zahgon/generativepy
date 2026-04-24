# Author:  Martin McBride
# Created: 2025-10-13
# Copyright (C) 2025, Martin McBride
# License: MIT
"""
The matplotlib module uses the matplotlib library to create 3D plots
"""
import dataclasses
import math
from dataclasses import dataclass

import PIL.Image

from generativepy.color import Color
from matplotlib import pyplot, cm
import numpy as np
from matplotlib.ticker import LinearLocator

MPL_DPI = 80


class Plot3dZofXY():

    def __init__(self, plt, width, height):
        """
        Args:
            plot: Pycairo drawing context - The context to draw on.

        Returns:
            self
        """
        self.plt = plt
        self.width = width
        self.height = height
        self.function = lambda x, y: 0
        self.start = (-5, -5, -5)
        self.extent = (10, 10, 10)
        self.divisions = (1, 1, 1)
        self.precision = 100
        self.cmap = cm.plasma
        self.elev = 30
        self.azim = -60
        self.contour_plot = True

    def of(self, function):
        pass

    def of_start(self, start):
        '''
        Sets the start value of the axes

        Args:
            start: (x, y, z) value of bottom left corner of axes

        Returns:
            self
        '''
        pass

    def of_extent(self, extent):
        '''
        Sets the range of the axes

        Args:
            extent: (x, y, z) range of axes

        Returns:
            self
        '''
        pass

    def with_divisions(self, divisions):
        '''
        Set divisions spacing

        Args:
            divisions: (x, y, z) spacing divisions in each direction

        Returns:
            self
        '''
        pass

    def with_colormap(self, cmap):
        '''
        Set color map.

        Args:
            cmap: a color map. Can use standard ones provided in maplotlib library, cm.plasma etc

        Returns:
            self
        '''
        pass

    def with_view_rot(self, elev, azim):
        '''
        Set view rotation.

        Args:
            elev: the elevation, in degrees
            elev: the azimuth, in degrees

        Returns:
            self
        '''
        pass

    def with_contour_plot(self, visible):
        '''
        Add a contour plot under main plat

        Args:
            visible: True to make contour plot visible

        Returns:
            self
        '''
        pass

    def get_ticks(self, start, extent, division):
        pass

    def render(self):
        pass

def resize_image(filepath, newsize):
    pass

def make_mpl_image(outfile, draw, width, height, channels=3):
    """
    Creates a Pycairo drawing context object, then calls the user supplied `draw` function to draw on the
    context. It then stores the image as a PNG file.

    The draw function must have the signature described for `example_draw_function`.

    Args:
        outfile: str - The path and filename for the output PNG file. The '.png' extension is optional, it will be added
                    if it isn't present.
        draw: function - A drawing function object, see below.
        pixel_width: int - The width of the image that will be created, in pixels.
        pixel_height: int - The height of the image that will be created, in pixels.
        channels: int - The number of colour channels, currently only supports 3. 3 for RGB.
    """
    pass

def example_mpl_draw_function(plt, pixel_width, pixel_height, frame_no, frame_count):
    """
    This is an example draw function for use with `make_mpl_image` and similar functions. It is a dummy function used to document the required parameters.

    Args:
        plt: matplotlib pyplot object
        pixel_width: int - The width of the image in pixels.
        pixel_height: int - The height of the image in pixels.
        frame_no: int - the number of the current frame. For single images this will always be 0. For animations this
                        paint function will be called `frame_count` times (once for each frame) with `frame_no` incrementing
                        by 1 each time (ie it counts from 0 to `frame_count` - 1.
        frame_count: int - The total number of frames being created.For single images this will always be 0. For animations
                           this will be set to the total number of frames in the animation.
    """
    pass



