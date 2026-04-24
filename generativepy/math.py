# Author:  Martin McBride
# Created: 2023-02-06
# Copyright (C) 2023, Martin McBride
# License: MIT
import math
"""
The math module provides basic implementation of 2D vectors and matrices.

There are other Python matrix libraries, but this library is geared towards vector graphics, and provides features such
as polar vectors and vector lerp (linear interpolation) that are useful for maths visualisation and animation.
"""

def isclose(a, b, rel_tol=1e-09, abs_tol=1e-12):
    """
    Check if two values a and b are equal to within a given tolerance

    Args:
        a: number - First value
        b: number - Second value
        rel_tol: number - Tolerance as a fraction of the absolute value of a or b (whichever is largest)
        abs_tol: number - Tolerance as an absolute value

    Returns:
        True if the numbers are close, false otherwise.
    """
    pass


class Matrix():
    """
    Class to represent a 2D transform matrix:

    ```
    | xx xy xt |
    | yx yy yt |
    ```
    """

    @staticmethod
    def unit():
        """
        Create a unit matrix

        Returns:
            The unit matrix.
        """
        pass

    @staticmethod
    def scale(scale_x, scale_y=None):
        """
        Create a scaling matrix

        Args:
            scale_x: Scale factor in x direction
            scale_y: Scale factor in y direction, defaults to scale_x

        Returns:
            New matrix
        """
        pass

    @staticmethod
    def translate(x, y):
        """
        Create a translation matrix

        Args:
            x: Translation in x direction
            y: Translation in y direction

        Returns:
            New matrix
        """
        pass

    @staticmethod
    def rotate(angle):
        """
        Create a rotation matrix

        Args:
            angle: Angle in radians, measured counterclockwise from positive x direction

        Returns:
            New matrix
        """
        pass

    @staticmethod
    def multiply(p, q):
        """
        Multiply two matrices

        Args:
            a: First matrix
            b: Second matrix

        Returns:
            New matrix
        """
        pass

    def __init__(self, xx, xy, xt, yx, yy, yt):
        pass

    def __iter__(self):
        pass

    def __len__(self):
        pass

    def __getitem__(self, index):
        pass

    def __eq__(self, other):
        pass

    def __neg__(self):
        pass

    def __add__(self, other):
        pass

    def __sub__(self, other):
        # add the negative of `other`
        pass

    def __mul__(self, other):
        # matrix * scalar
        pass

    def __rmul__(self, other):
        pass

    def __truediv__(self, other):

        # matrix / scalar
        pass

    def __floordiv__(self, other):

        # matrix // scalar
        pass

    def __repr__(self):
        pass

    def __str__(self):
        pass


class Vector():
    """
    Class to represent a 2-vector including most of its common operations
    This is based on easy_vector https://github.com/DariusMontez/easy_vector
    The main changes are to make the object immutable, and measuring angles in radians rather than degrees
    """

    @staticmethod
    def polar(length, angle):
        """
        Create a vector based on a length and angle

        Args:
            length: Length of vector
            angle: Angle in radians, measured counterclockwise from positive x direction

        Returns:
            New vector
        """
        pass

    @staticmethod
    def matrix_premultiply(m, v):
        """
        Multiply a matrix (first) and a vector (second)

        Args:
            m: matrix
            v: vector

        Returns:
            New vector
        """
        pass

    def __init__(self, *args):
        """
        Can either accept 2 number, or a tuple containing 2 numerical elements.

        Args:
            args: various - see above

        Returns:
            Self
        """
        pass

    def transform(self, m):
        """
        Transform this vector by a matrix. The vector is pre-multiplied by the matrix

        Args:
            m: matrix

        Returns:
            New transformed vector
        """
        pass

    def scale(self, scale_x, scale_y=None):
        """
        Scale this vector by a factor.

        Args:
            scale_x: scale factor in x direction.
            scale_y: scale factor in y direction. If this is None, scale by scale_x in both directions.

        Returns:
            New scaled vector
        """
        pass

    def translate(self, x, y):
        """
        Translate this vector by (x, y),

        Args:
            x: translation amount in x direction.
            y: translation amount in y direction.

        Returns:
            New translated vector
        """
        pass

    def rotate(self, angle):
        """
        Rotate this vector by (x, y),

        Args:
            x: rotation amount in x direction.
            y: rotation amount in y direction.

        Returns:
            New rotated vector
        """
        pass

    def lerp(self, other, factor):
        """
        Interpolate between this vector and other.

        The `factor` parameter works like this:

        * 0 - result is self
        * 1 - result is other
        * 0 to 1 - result between self and other
        * > 1 - result extensds beyond other
        * < 0 - result extends backwards before other

        Args:
            other: Vector - the other vector
            factor: number - The interpolation amount.

        Returns:
            New rotated vector
        """
        pass

    def __iter__(self):
        pass

    def __len__(self):
        pass

    def __getitem__(self, index):
        pass

    def __eq__(self, other):
        pass

    def __neg__(self):
        pass

    def __add__(self, other):
        pass

    def __sub__(self, other):
        # add the negative of `other`
        pass

    def __mul__(self, other):

        # vector * scalar
        pass

    def __rmul__(self, other):
        pass

    def __truediv__(self, other):

        # vector / scalar
        pass

    def __floordiv__(self, other):

        # vector / scalar
        pass

    @property
    def x(self):
        """
        Read-only property returns x component of vector.
        """
        pass

    @property
    def y(self):
        """
        Read-only property returns y component of vector.
        """
        pass

    @property
    def length(self):
        """
        Read-only property returns length of vector.
        """
        pass

    @property
    def angle(self):
        """
        Read-only property returns angle of vector.
        """
        pass

    @property
    def unit(self):
        """
        Read-only property returns a unit vector with the same angle as this vector
        """
        pass

    # String representation
    def __repr__(self):
        pass

    def __str__(self):
        pass

class Vector3:
    """
    Class to represent a 3-vector including most of its common operations
    """

    def __init__(self, *args):
        """
        Can either accept 3 numbers, or a tuple containing 3 numerical elements.

        Args:
            args: various - see above

        Returns:
            Self
        """
        pass

    def lerp(self, other, factor):
        """
        Interpolate between this vector and other.

        The `factor` parameter works like this:

        * 0 - result is self
        * 1 - result is other
        * 0 to 1 - result between self and other
        * > 1 - result extensds beyond other
        * < 0 - result extends backwards before other

        Args:
            other: Vector3 - the other vector
            factor: number - The interpolation amount.

        Returns:
            New rotated vector
        """
        pass

    def __iter__(self):
        pass

    def __len__(self):
        pass

    def __getitem__(self, index):
        pass

    def __eq__(self, other):
        pass

    def __neg__(self):
        pass

    def __add__(self, other):
        pass

    def __sub__(self, other):
        # add the negative of `other`
        pass

    def __mul__(self, other):

        # vector * scalar
        pass

    def __rmul__(self, other):
        pass

    def __truediv__(self, other):

        # vector / scalar
        pass

    def __floordiv__(self, other):

        # vector / scalar
        pass

    @property
    def x(self):
        """
        Read-only property returns x component of vector.
        """
        pass

    @property
    def y(self):
        """
        Read-only property returns y component of vector.
        """
        pass

    @property
    def z(self):
        """
        Read-only property returns z component of vector.
        """
        pass

    # String representation
    def __repr__(self):
        pass

    def __str__(self):
        pass


