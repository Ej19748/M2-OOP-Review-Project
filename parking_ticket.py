import math


class ParkingTicket:
    """
    This class simulates a parking ticket for illegally parked cars.
    """

    def __init__(self, parked_car, police_officer, illegal_minutes):
        """
        Initialize a ParkingTicket object.

        Args:
            parked_car (ParkedCar): The car that was illegally parked
            police_officer (PoliceOfficer): The officer issuing the ticket
            illegal_minutes (int): Number of minutes the car was illegally parked
        """
        self.car = parked_car
        self.officer_name = police_officer.name
        self.badge_number = police_officer.badge_number
        self.illegal_minutes = illegal_minutes
        self.fine = self.calculate_fine()

    def calculate_fine(self):
        """
        Calculate the fine for illegal parking.

        Fine structure:
        - $25 for the first hour or part of an hour
        - $10 for each additional hour or part of an hour

        Returns:
            float: The total fine amount
        """
        if self.illegal_minutes <= 0:
            return 0.0

        # Convert minutes to hours, rounding up using math.ceil
        hours_over = math.ceil(self.illegal_minutes / 60.0)

        # Calculate fine: $25 for first hour + $10 for each additional hour
        if hours_over == 1:
            return 25.0
        else:
            return 25.0 + (hours_over - 1) * 10.0

    def print_ticket(self):
        """Print the parking ticket details."""
        print("\n" + "="*50)
        print("           PARKING VIOLATION TICKET")
        print("="*50)
        print(f"Car Details: {self.car.make} {self.car.model}")
        print(f"Color: {self.car.color}")
        print(f"License: {self.car.license_number}")
        print(f"Minutes Illegally Parked: {self.illegal_minutes}")
        print(f"Fine Amount: ${self.fine:.2f}")
        print(f"Officer: {self.officer_name}")
        print(f"Badge Number: {self.badge_number}")
        print("="*50)

    def __str__(self):
        """Return a string representation of the parking ticket."""
        return (f"Parking Ticket - {self.car.make} {self.car.model} "
                f"({self.car.license_number}) - Fine: ${self.fine:.2f} - "
                f"Officer: {self.officer_name} ({self.badge_number})")