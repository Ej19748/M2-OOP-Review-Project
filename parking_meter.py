class ParkingMeter:
  """
  This class simulates a parking meter that tracks purchased parking time.
  """

  def __init__(self, minutes_purchased=60):
      """
      Initialize a ParkingMeter object.

      Args:
          minutes_purchased (int): Minutes of parking time purchased (default: 60)
      """
      self._minutes_purchased = minutes_purchased  # Private attribute

      # Validate initial minutes_purchased value
      if minutes_purchased <= 0:
          raise ValueError("Minutes purchased must be positive")

  @property
  def minutes_purchased(self):
      """Getter for minutes_purchased (private attribute)."""
      return self._minutes_purchased

  @minutes_purchased.setter
  def minutes_purchased(self, value):
      """
      Setter for minutes_purchased with validation.

      Args:
          value (int): Number of minutes purchased

      Raises:
          ValueError: If value is less than or equal to 0
      """
      if value <= 0:
          raise ValueError("Minutes purchased must be positive")
      self._minutes_purchased = value

  def __str__(self):
      """Return a string representation of the parking meter."""
      return f"Parking Meter - {self.minutes_purchased} minutes purchased"