from rectangle import Rectangle


class Square(Rectangle):
    """
    Square class that inherits from Rectangle.

    Represents a square with equal length and width dimensions.
    """

    def __init__(self, s, n="Square"):
        """
        Initialize a Square object.

        Args:
            s (float): side length of the square
            n (str): name of the square (default: "Square")
        """
        self._side = float(s)
        # Call Rectangle constructor with side as both length and width
        super().__init__(s, s, n)
        # Ensure the name is set in the base BasicShape class
        self.set_name(n)

    @property
    def side(self):
        """Getter for side length."""
        return self._side

    @side.setter
    def side(self, value):
        """
        Setter for side length that automatically recalculates area.

        Args:
            value (float): new side length value
        """
        if value < 0:
            raise ValueError("Side length cannot be negative")
        self._side = float(value)
        # Update both length and width in the parent Rectangle class
        self._length = value
        self._width = value
        self.calc_area()  # Automatically recalculate area

    def __str__(self):
        """Return string representation of the square."""
        return f"{self.name}: Side={self.side}, Area={self.area}"