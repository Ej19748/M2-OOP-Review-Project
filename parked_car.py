class ParkedCar:
  """
  This class simulates a parked car with identity information and parking duration.
  """

  def __init__(self, make, model, color, license_number, minutes_parked=60):
      """
      Initialize a ParkedCar object.

      Args:
          make (str): The make of the car
          model (str): The model of the car
          color (str): The color of the car
          license_number (str): The license plate number
          minutes_parked (int): Minutes the car has been parked (default: 60)
      """
      self.make = make
      self.model = model
      self.color = color
      self.license_number = license_number
      self._minutes_parked = minutes_parked  # Private attribute

      # Validate initial minutes_parked value
      if minutes_parked <= 0:
          raise ValueError("Minutes parked must be positive")

  @property
  def minutes_parked(self):
      """Getter for minutes_parked (private attribute)."""
      return self._minutes_parked

  @minutes_parked.setter
  def minutes_parked(self, value):
      """
      Setter for minutes_parked with validation.

      Args:
          value (int): Number of minutes parked

      Raises:
          ValueError: If value is less than or equal to 0
      """
      if value <= 0:
          raise ValueError("Minutes parked must be positive")
      self._minutes_parked = value

  def __str__(self):
      """Return a string representation of the parked car."""
      return (f"{self.color} {self.make} {self.model} "
              f"(License: {self.license_number}) - "
              f"Parked for {self.minutes_parked} minutes")