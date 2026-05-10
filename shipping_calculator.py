"""
Elise Osmun
IS 303 - A02

This program calculates shipping cost based on package weight and
destination zone.

Inputs:
- Customer name (string)
- Package weight in pounds (float)
- Destination zone: local, regional, or national (string)

Processes:
- Validate weight (must be positive)
- Validate zone (must be local, regional, or national)
- Determine base rate from weight tier (under 2 lbs, 2-10 lbs, over 10 lbs)
- Apply zone multiplier (local = 1.1, regional = 1.5, national = 2.5)
- Calculate total shipping cost

Outputs:
- Print customer name, weight, zone, and total shipping cost
- Print error message if any input is invalid

"""
#inputs
name = input ("Name: ")
pkg_weight = float(input("Package weight (lbs): "))
destination = input("Is the destination local, regional, or national: ")

ship_cost1 = 0

base_rate = 8    

destination = destination.lower()

#validation
if pkg_weight <= 0 or pkg_weight > 500:
    print("Invalid weight! Please enter a number between 0 and 500.")
    ship_cost = 0

#package weight tiers
elif pkg_weight <= 2:
    ship_cost = 1
elif pkg_weight <= 10:
    ship_cost = 2
else:
    ship_cost = 4

almost_total = base_rate + ship_cost

#apply the destination multiplier
if destination == "local":
    ship_cost1 = almost_total*1.1
elif destination == "regional":
    ship_cost1 = almost_total*1.5
elif destination == "national":
    ship_cost1 = almost_total*2.5
else:
    print("Your response is invalid, please enter local, regional, or national.")

total = ship_cost1

print(f"{name}, your {pkg_weight} pound package will ship {destination} for ${total: .2f}.")