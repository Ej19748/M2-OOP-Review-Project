from basic_shape import BasicShape


class Rectangle(BasicShape):
    """
    Rectangle class that inherits from BasicShape.

    Represents a rectangle with length and width dimensions.
    """

    def __init__(self, l, w, n="Rectangle"):
        """
        Initialize a Rectangle object.

        Args:
            l (float): length of the rectangle
            w (float): width of the rectangle
            n (str): name of the rectangle (default: "Rectangle")
        """
        super().__init__()
        self._length = float(l)
        self._width = float(w)
        self.name = n
        self.calc_area()  # Calculate and store the initial area

    def calc_area(self):
        """Calculate the area of the rectangle (length * width) and store it."""
        self._area = self._length * self._width

    @property
    def length(self):
        """Getter for length."""
        return self._length

    @length.setter
    def length(self, value):
        """
        Setter for length that automatically recalculates area.

        Args:
            value (float): new length value
        """
        if value < 0:
            raise ValueError("Length cannot be negative")
        self._length = float(value)
        self.calc_area()  # Automatically recalculate area

    @property
    def width(self):
        """Getter for width."""
        return self._width

    @width.setter
    def width(self, value):
        """
        Setter for width that automatically recalculates area.

        Args:
            value (float): new width value
        """
        if value < 0:
            raise ValueError("Width cannot be negative")
        self._width = float(value)
        self.calc_area()  # Automatically recalculate area

    def __str__(self):
        """Return string representation of the rectangle."""
        return f"{self.name}: Length={self.length}, Width={self.width}, Area={self.area}"