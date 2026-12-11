import conversions as convert
import destinations as dest
import validation as val
import calculations as cal
import display as dis
import time as clock

"""
Input: Velocity and Distance
Output: Time
"""

# inputs for the velocity and validates it
speed = val.get_validate_velocity()

# Inputs for the planetary system and valitates it
planetary_system = val.get_validate_planetary_system()

# Inputs for the planet and valitates it
planet = val.get_validate_planet(planetary_system)

# Uses the selected planet to get the distance between it and our planet(Earth) in meters
destination = dest.destination[planetary_system][planet]
distance = destination["m"]

# Shows the user the distance between the destination and our planet using different units
dis.display_destination(destination, planet)

# Displays an interactive sequence to create suspense while the user waits
dis.slow_print(2)

# calculates the time using the speed(m/s) and the distance(m)
time = cal.get_time(speed, distance)

# output the time in this format: "30 years, 340 days, 20 hours, 5 minutes and 43 seconds"
print("Estimated travel time:")
clock.sleep(1)
print(convert.time_conversion(time))
