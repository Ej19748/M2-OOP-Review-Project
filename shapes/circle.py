import math
from basic_shape import BasicShape


class Circle(BasicShape):
    """
    Circle class that inherits from BasicShape.

    Represents a circle with center coordinates and radius.
    """

    def __init__(self, x, y, r, n="Circle"):
        """
        Initialize a Circle object.

        Args:
            x (float): x-coordinate of the center
            y (float): y-coordinate of the center
            r (float): radius of the circle
            n (str): name of the circle (default: "Circle")
        """
        super().__init__()
        self._x_center = float(x)
        self._y_center = float(y)
        self._radius = float(r)
        self.name = n
        self.calc_area()  # Calculate and store the initial area

    def calc_area(self):
        """Calculate the area of the circle (π * r²) and store it."""
        self._area = math.pi * (self._radius ** 2)

    @property
    def x_center(self):
        """Getter for x-coordinate of center."""
        return self._x_center

    @property
    def y_center(self):
        """Getter for y-coordinate of center."""
        return self._y_center

    @property
    def radius(self):
        """Getter for radius."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """
        Setter for radius that automatically recalculates area.

        Args:
            value (float): new radius value
        """
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = float(value)
        self.calc_area()  # Automatically recalculate area

    def __str__(self):
        """Return string representation of the circle."""
        return f"{self.name}: Center=({self.x_center}, {self.y_center}), Radius={self.radius}, Area={self.area:.5f}"