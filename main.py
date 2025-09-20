#!/usr/bin/env python3
"""
Parking Ticket System Demonstration Program

This program demonstrates the four classes (ParkedCar, ParkingMeter, 
ParkingTicket, PoliceOfficer) with various real-world scenarios.
"""

from parked_car import ParkedCar
from parking_meter import ParkingMeter
from parking_ticket import ParkingTicket
from police_officer import PoliceOfficer


def scenario_1_legal_parking():
    """Scenario 1: A Car Is Parked Legally"""
    print("\n" + "="*60)
    print("SCENARIO 1: A Car Is Parked Legally")
    print("="*60)

    # Create objects
    car = ParkedCar("Toyota", "Camry", "Red", "XYZ123", 30)
    meter = ParkingMeter(40)
    officer = PoliceOfficer("John Doe", "5678")

    print(f"Car: {car}")
    print(f"Meter: {meter}")
    print(f"Officer: {officer}")

    # Inspect the car
    ticket = officer.inspect_car(car, meter)

    if ticket is None:
        print("\n✓ RESULT: No ticket issued - Car is legally parked!")
        print(f"  Parked time ({car.minutes_parked} min) is within purchased time ({meter.minutes_purchased} min)")
    else:
        ticket.print_ticket()


def scenario_2_illegal_parking_under_hour():
    """Scenario 2: A Car Is Parked Illegally (Less Than an Hour Over Time)"""
    print("\n" + "="*60)
    print("SCENARIO 2: A Car Is Parked Illegally (Less Than an Hour Over Time)")
    print("="*60)

    # Create objects
    car = ParkedCar("Honda", "Accord", "Blue", "ABC987", 70)
    meter = ParkingMeter(60)
    officer = PoliceOfficer("Jane Smith", "1234")

    print(f"Car: {car}")
    print(f"Meter: {meter}")
    print(f"Officer: {officer}")

    # Inspect the car
    ticket = officer.inspect_car(car, meter)

    if ticket is None:
        print("\n✓ RESULT: No ticket issued - Car is legally parked!")
    else:
        print(f"\n⚠️  VIOLATION DETECTED: Over time by {ticket.illegal_minutes} minutes")
        ticket.print_ticket()


def scenario_3_illegal_parking_multiple_hours():
    """Scenario 3: A Car Is Parked Illegally (Multiple Hours Over Time)"""
    print("\n" + "="*60)
    print("SCENARIO 3: A Car Is Parked Illegally (Multiple Hours Over Time)")
    print("="*60)

    # Create objects
    car = ParkedCar("Ford", "Mustang", "Black", "LMN456", 190)
    meter = ParkingMeter(60)
    officer = PoliceOfficer("James Brown", "4321")

    print(f"Car: {car}")
    print(f"Meter: {meter}")
    print(f"Officer: {officer}")

    # Inspect the car
    ticket = officer.inspect_car(car, meter)

    if ticket is None:
        print("\n✓ RESULT: No ticket issued - Car is legally parked!")
    else:
        print(f"\n⚠️  VIOLATION DETECTED: Over time by {ticket.illegal_minutes} minutes")
        print(f"   Fine calculation: First hour ($25) + {ticket.illegal_minutes // 60} additional hours (${(ticket.illegal_minutes // 60) * 10})")
        ticket.print_ticket()


def scenario_4_multiple_cars():
    """Scenario 4: Multiple Cars in a Parking Lot"""
    print("\n" + "="*60)
    print("SCENARIO 4: Multiple Cars in a Parking Lot")
    print("="*60)

    # Create a single officer for all inspections
    officer = PoliceOfficer("Sarah Green", "9999")
    print(f"Officer on duty: {officer}")

    # Create multiple car-meter pairs with mixed parking durations
    parking_data = [
        # (make, model, color, license, parked_minutes, purchased_minutes, description)
        ("Nissan", "Altima", "White", "JKL321", 60, 60, "Legally parked - exactly on time"),
        ("Chevy", "Malibu", "Silver", "QWE789", 80, 60, "Illegally parked - 20 minutes over"),
        ("BMW", "X5", "Black", "BMW999", 500, 60, "Severely over time - 440 minutes over"),
        ("Mazda", "3", "Blue", "MAZ321", 45, 60, "Legally parked - time remaining"),
        ("Tesla", "Model 3", "White", "TSL123", 125, 60, "Illegally parked - over 1 hour"),
    ]

    ticket_count = 0
    legal_count = 0

    for i, (make, model, color, license, parked_min, purchased_min, description) in enumerate(parking_data, 1):
        print(f"\n--- Car {i}: {description} ---")
        car = ParkedCar(make, model, color, license, parked_min)
        meter = ParkingMeter(purchased_min)

        print(f"  {car}")
        print(f"  {meter}")

        # Inspect the car
        ticket = officer.inspect_car(car, meter)

        if ticket is None:
            print(f"  ✓ No ticket issued - Car is legally parked!")
            legal_count += 1
        else:
            print(f"  ⚠️  VIOLATION: Over time by {ticket.illegal_minutes} minutes - Fine: ${ticket.fine:.2f}")
            ticket_count += 1

    print(f"\n--- PARKING LOT SUMMARY ---")
    print(f"Total cars inspected: {len(parking_data)}")
    print(f"Tickets issued: {ticket_count}")
    print(f"Cars legally parked: {legal_count}")


def main():
    """Main demonstration program"""
    print("PARKING TICKET SYSTEM DEMONSTRATION")
    print("This program demonstrates the parking ticket system with four scenarios.")

    try:
        # Run all four scenarios
        scenario_1_legal_parking()
        scenario_2_illegal_parking_under_hour()
        scenario_3_illegal_parking_multiple_hours()
        scenario_4_multiple_cars()

        print("\n" + "="*60)
        print("DEMONSTRATION COMPLETED SUCCESSFULLY")
        print("="*60)

    except Exception as e:
        print(f"\nError during demonstration: {e}")


if __name__ == "__main__":
    main()