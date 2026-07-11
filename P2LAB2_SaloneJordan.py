# Jordan Salone
# 6/23/26
# P2LAB2 - Vehicle MPG Calculator
# This program stores vehicle MPG values in a dictionary,
# displays the available vehicles, and calculates the
# gallons of gas needed for a specified trip.
# Create the dictionary
vehicles = {
    "Camaro": 18.21,
    "Prius": 52.36,
    "Model S": 110,
    "Silverado": 26
}

# Store and display the keys
keys = vehicles.keys()
print(keys)

# Get vehicle choice from user
vehicle = input("Enter a vehicle to see its mpg: ")

# Display the MPG of the selected vehicle
print(f"\nThe {vehicle} gets {vehicles[vehicle]} mpg.")

# Get miles to drive
miles = float(input(f"How many miles will you drive the {vehicle}? "))

# Calculate gallons needed
gallons_needed = miles / vehicles[vehicle]

# Display gallons needed
print(f"\n{gallons_needed:.2f} gallon(s) of gas are needed to drive the {vehicle} {miles} miles.")