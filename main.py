import conversions as convert
import destinations as dest
import re

"""
Input: Velocity and Distance
Output: Time
"""

# TODO commit main.py, conversion.py, destination.py  now: name: "Setting velocity, time, validation, conversion and destination"
# TODO commit main and validation.py name: "Organizing the validation"
# TODO commit main.py and calculation.py name: "Setting time calculation"
# TODO commit conversion.py name: "Time convertion"
# TODO commit main.py name: "Final Version"


# inputs for the velocity
while True:
    try:
        velocity = input("\nInput the velocity (put the unit in the final)\n ")
        result = re.match(r"(-?\d+(\.\d+)?)\s*(.*)", velocity)
        speed = float(result.group(1).strip())
        v_unit = result.group(3).strip().lower()
        speed = convert.conversion(speed, v_unit)
        v_unit = "m/s"
        print(speed, v_unit)

        if speed is False:
            print("Please input a valid velocity unit")
            continue

        elif speed <= 0:
            print("If you want to get in your destination the velocity needs to be positive")
            continue

        break

    except ValueError:
        print("Please input a valid speed")
        continue

    except AttributeError:
        print("Please input clearly the velocity (without leading words)")
        continue


# Inputs for the destination
while True:
    planetary_system = input("\nInsert the planetary sistem where your destination is located:\n ")

    for destine in dest.destination.keys():
        if destine.lower() == planetary_system.lower():
            planetary_system = destine

    if planetary_system not in dest.destination:
        print("Planetary System not found")
        continue

    break


while True:
    planet = input(f"\nWhat is your destination in the {planetary_system}?\n ")

    # subsitutes the probably bad writen input by the write writing
    for destine in dest.destination[planetary_system].keys():
        if destine.lower() == planet.lower():
            planet = destine

    if planet not in dest.destination[planetary_system]:
        print(f"{planet} doesn't exist in the {planetary_system}")
        continue

    distance = dest.destination[planetary_system][planet]["m"]
    break

# Shows the user the distance between the destination and our planet using each unit
print("\nThe distance from Earth is:")

print(f"{dest.destination[planetary_system][planet]["ly"]} light-years")
print(f"{dest.destination[planetary_system][planet]["AU"]} AU(Astronomical Units)")
print(f"{dest.destination[planetary_system][planet]["mi"]} mi")
print(f"{dest.destination[planetary_system][planet]["km"]} km")
print(f"{distance} m\n")



#TODO outputs the time that the journey would take
# print("Estimated travel time:")
...
# print("30 years, 340 days, 20 hours, 5 minutes and 43 seconds")
