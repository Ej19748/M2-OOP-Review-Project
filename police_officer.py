from parked_car import ParkedCar
from parking_meter import ParkingMeter


class PoliceOfficer:
    """
    This class simulates a police officer who inspects parked cars for violations.
    """

    def __init__(self, name, badge_number):
        """
        Initialize a PoliceOfficer object.

        Args:
            name (str): The officer's name
            badge_number (str): The officer's badge number
        """
        self.name = name
        self.badge_number = badge_number

    def inspect_car(self, parked_car, parking_meter):
        """
        Inspect a parked car to determine if it's illegally parked.

        Args:
            parked_car (ParkedCar): The car to inspect
            parking_meter (ParkingMeter): The parking meter for that space

        Returns:
            ParkingTicket or None: A ticket if the car is illegally parked, None otherwise
        """
        # Import here to avoid circular import
        from parking_ticket import ParkingTicket

        # Calculate if the car is parked illegally
        illegal_minutes = parked_car.minutes_parked - parking_meter.minutes_purchased

        if illegal_minutes > 0:
            # Car is illegally parked, issue a ticket
            return ParkingTicket(parked_car, self, illegal_minutes)
        else:
            # Car is legally parked
            return None

    def __str__(self):
        """Return a string representation of the police officer."""
        return f"Officer {self.name} (Badge: {self.badge_number})"