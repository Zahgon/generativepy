# Author:  Martin McBride
# Created: 2021-05-27
# Copyright (C) 2021, Martin McBride
# License: MIT

import numpy as np
from generativepy.color import Color

class Shader():

    def __init__(self):
        pass

    def get_code(self):
        pass


class FlatColorVertexShader(Shader):

    def __init__(self):
        pass


class FlatColorFragmentShader(Shader):

    def __init__(self):
        pass


class FlatColorProgram:

    def __init__(self, ctx):
        pass

    def set_uniform(self, z_near=0.1, z_far=1000.0, ratio=1, fovy=20, eye=(1, 0, 0), center=(0, 0, 0), up=(0, 1, 1)):
        pass

    def set_value(self, name, value):
        pass

    def get_program(self):
        pass


class Triangle():

    def __init__(self, v0, v1, v2):
        pass

    def get_flat_color(self, color):
        pass

class Triangles():

    def __init__(self, *args):
        pass

    def get_flat_color(self, color):
        pass

