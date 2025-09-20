from abc import ABC, abstractmethod


class BasicShape(ABC):
    """
    Abstract base class for geometric shapes.

    This class defines the common interface and attributes that all shapes must have.
    """

    def __init__(self):
        """Initialize the basic shape with protected attributes."""
        self._area = 0.0
        self._name = ""

    @property
    def area(self):
        """Getter for the area attribute."""
        return self._area

    @area.setter
    def area(self, value):
        """Setter for the area attribute."""
        if value < 0:
            raise ValueError("Area cannot be negative")
        self._area = value

    @property
    def name(self):
        """Getter for the name attribute."""
        return self._name

    @name.setter
    def name(self, value):
        """Setter for the name attribute."""
        self._name = str(value)

    def set_name(self, value):
        """Helper method to set the name."""
        self._name = str(value)

    @abstractmethod
    def calc_area(self):
        """
        Abstract method to calculate the area of the shape.

        This method must be implemented by all subclasses.
        """
        pass