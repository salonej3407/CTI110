#Jordan Salone
#6/27/26
#P2HW1
# This program calculates the remaining balance of a travel budget after accounting for expenses such as gas, accommodation, and food.
# Collect inputs
destination = input("Enter destination: ")
budget = float(input("Enter initial budget: $"))
gas = float(input("Enter fuel cost: $"))
accommodation = float(input("Enter accommodation cost: $"))
food = float(input("Enter food cost: $"))

# Calculate remaining balance
remaining = budget - gas - accommodation - food

# Display results
print("\n------------Travel Expenses------------")
print(f"{'Location:':20}{destination}")
print(f"{'Initial Budget:':20}${budget:.2f}")
print(f"{'Fuel:':20}${gas:.2f}")
print(f"{'Accommodation:':20}${accommodation:.2f}")
print(f"{'Food:':20}${food:.2f}")
print("---------------------------------------")
print(f"{'Remaining Balance:':20}${remaining:.2f}")