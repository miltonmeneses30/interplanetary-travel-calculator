import conversions as convert
import destinations as dest
import validation as val
import calculations as cal
import re

"""
Input: Velocity and Distance
Output: Time
"""

# TODO commit main.py and calculation.py name: "Setting time calculation"
# TODO commit conversion.py name: "Time convertion"
# TODO commit main.py name: "Final Version"


# inputs for the velocity and valitates it
speed = val.get_valitate_velocity()

# Inputs for the planetary system and valitates it
planetary_system = val.get_validate_planetary_system()

# Inputs for the planet and valitates it
planet = val.get_validate_planet(planetary_system)

# Uses the selected planet to get the distance between it and our planet(Earth)
distance = dest.destination[planetary_system][planet]["m"]

# Shows the user the distance between the destination and our planet using different units
print(f"\nThe distance from Earth to {planet} is:")

print(f"{dest.destination[planetary_system][planet]["ly"]} light-years")
print(f"{dest.destination[planetary_system][planet]["AU"]} AU(Astronomical Units)")
print(f"{dest.destination[planetary_system][planet]["mi"]} mi")
print(f"{dest.destination[planetary_system][planet]["km"]} km")
print(f"{distance} m\n")



#TODO outputs the time that the journey would take
# print("Estimated travel time:")
...
# print("30 years, 340 days, 20 hours, 5 minutes and 43 seconds")
