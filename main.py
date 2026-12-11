import conversions as convert
import destinations as dest
import validation as val
import calculations as cal

"""
Input: Velocity and Distance
Output: Time
"""

# TODO prepare README.md


# inputs for the velocity and valitates it
speed = val.get_valitate_velocity()

# Inputs for the planetary system and valitates it
planetary_system = val.get_validate_planetary_system()

# Inputs for the planet and valitates it
planet = val.get_validate_planet(planetary_system)

# Uses the selected planet to get the distance between it and our planet(Earth) in meters
distance = dest.destination[planetary_system][planet]["m"]

# Shows the user the distance between the destination and our planet using different units
print(f"\nThe distance from Earth to {planet} is approximately:")

# TODO use a old function ...time, from that one game of typing to make this information display slowly to the user

print(f" {dest.destination[planetary_system][planet]["ly"]:_} light-years")
print(f" {dest.destination[planetary_system][planet]["AU"]:_.2f} AU(Astronomical Units)")
print(f" {dest.destination[planetary_system][planet]["mi"]:_} mi")
print(f" {dest.destination[planetary_system][planet]["km"]:_} km")
print(f" {distance:_} m\n")


# calculates the time using the speed(m/s) and the distance(m)
time = cal.get_time(speed, distance)

# output the time in this format: "30 years, 340 days, 20 hours, 5 minutes and 43 seconds"
print("Estimated travel time:")
print(convert.time_conversion(time))
