#Jordan Salone
# 6/23/26
# P2LAB1 - Circle Calculations
# This program calculates the diameter, circumference,
# and area of a circle based on a user-provided radius.
import math

# Get radius from the user
radius = float(input("What is the radius of the circle? "))

# Calculate values
diameter = 2 * radius
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2

# Display results with required formatting
print(f"\nThe diameter of the circle is {diameter:.1f}")
print(f"\nThe circumference of the circle is {circumference:.2f}")
print(f"\nThe area of the circle is {area:.2f}")

