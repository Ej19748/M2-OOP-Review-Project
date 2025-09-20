#!/usr/bin/env python3
"""
Shapes Test Program

This program demonstrates polymorphism and automatic area recalculation
with the BasicShape inheritance hierarchy.
"""

import sys
import os

# Add the current directory to the path to import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from basic_shape import BasicShape
from circle import Circle
from rectangle import Rectangle
from square import Square


def main():
    """Main test program demonstrating the shapes system."""
    print("ABSTRACT BASE CLASS AND INHERITANCE DEMONSTRATION")
    print("="*60)

    # Create a list to hold instances of shapes
    shapes = []

    # Add two unique Rectangle objects
    shapes.append(Rectangle(10, 20, "Rectangle_1"))
    shapes.append(Rectangle(20, 30, "Rectangle_2"))

    # Add two unique Circle objects  
    shapes.append(Circle(0, 0, 4, "Circle_1"))
    shapes.append(Circle(5, 5, 9, "Circle_2"))

    # Add one Square object
    shapes.append(Square(10, "Square"))

    # Step 3: Display all shapes using polymorphism
    print("\n--- Polymorphism check ---")
    for shape in shapes:
        print(f"{shape.name} Area = {shape.area:.5f}")

    # Step 4: Demonstrate getter/setter functionality with automatic recalculation
    print("\n--- Getter/setter check")

    # Test Circle - modify radius and show area recalculation
    circle = shapes[2]  # Circle_1
    print(f"{circle.name} Current: {circle.radius} {circle.area:.5f}")
    circle.radius = circle.radius * 2  # Double the radius
    print(f"{circle.name} Doubled: {circle.radius} {circle.area:.5f}")

    # Test Rectangle - modify length and width and show area recalculation
    rectangle = shapes[0]  # Rectangle_1
    print(f"{rectangle.name} Current: {rectangle.length} {rectangle.width} {rectangle.area}")
    rectangle.length = rectangle.length * 2  # Double the length
    rectangle.width = rectangle.width * 2  # Double the width
    print(f"{rectangle.name} Doubled: {rectangle.length} {rectangle.width} {rectangle.area}")

    # Test Square - modify side and show area recalculation
    square = shapes[4]  # Square
    print(f"{square.name} Current: {square.side} {square.area}")
    square.side = square.side * 2  # Double the side
    print(f"{square.name} Doubled: {square.side} {square.area}")

    print("\n--- Validation Testing ---")
    # Test validation (should raise errors)
    try:
        print("Testing negative radius...")
        test_circle = Circle(0, 0, 5)
        test_circle.radius = -3  # Should raise ValueError
    except ValueError as e:
        print(f"✓ Correctly caught error: {e}")

    try:
        print("Testing negative rectangle dimensions...")
        test_rect = Rectangle(5, 5)
        test_rect.length = -2  # Should raise ValueError
    except ValueError as e:
        print(f"✓ Correctly caught error: {e}")

    try:
        print("Testing negative square side...")
        test_square = Square(5)
        test_square.side = -4  # Should raise ValueError  
    except ValueError as e:
        print(f"✓ Correctly caught error: {e}")

    print("\n--- Demonstration Complete ---")
    print("All classes successfully demonstrate:")
    print("• Abstract base class inheritance")
    print("• Polymorphism through shared interface")
    print("• Automatic area recalculation")
    print("• Property getter/setter validation")


if __name__ == "__main__":
    main()