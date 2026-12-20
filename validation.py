# Interplanetary Travel Calculator
# Copyright (C) 2026 miltonmeneses30
# Licensed under GNU GPL v3.0. See the LICENSE file for details.

import conversions as convert
import destinations as dest
import re


def get_validate_velocity():
    """
    Validates the inputted velocity, and continues prompting the user until he inputs a valid velocity
    result.group(1) = speed
    result.group(2) = contains the decimal part(if the number have)
    result.group(3) = unit
    """
    while True:
        try:
            velocity = input("\nInput the velocity (put the unit in the final)\n ").replace(" ", "").replace("_", "")
            if not velocity:
                print("No input detected. Please enter a velocity (e.g. 300 km/h).")
                continue

            # from the input separates the speed and the unit
            result = re.match(r"(-?\d+(\.\d+)?)\s*(.*)", velocity)
            speed = float(result.group(1))
            v_unit = result.group(3).lower()

            # converts the speed to m/s
            speed = convert.speed_conversion(speed, v_unit)
            v_unit = "m/s"

            if speed is False:
                # convert.conversion() returns False when the unit isn't recognized 
                print("Please input a valid velocity unit")
                continue

            elif speed <= 0:
                print("If you want to get in your destination the velocity needs to be positive")
                continue

            elif speed > 299_792_458:
                print("It is impossible to travel faster than light")
                print("Didn't you study physics")
                continue

            # shows the user the converted velocity in m/s
            print(f"{speed:.2f}", v_unit)

            if speed == 299_792_458:
                print("An object with mass can't reach the light speed")

            return speed


        except ValueError:
            # if float() contain as argument a word, it raises a ValueError
            print("Please input a valid speed")
            continue

        except AttributeError:
            # if the inputted velocity have letters in the beginning, re.match() will give None, and result.group() will raise an AttributeError
            print("Please input clearly the velocity (without leading words)")
            continue




def get_validate_planetary_system():
    """
        Validates the inputted planetary system, and continues prompting the user until he inputs a valid planetary system.
        It works by converting the inputted planetary system
    and every planetary system of the dictionary dest.destination to lowercase.
        So that we can viably check if it exists in the dictionary dest.destination
    and also putting the name in the right case(whether it should be capitalized or all upper case).

    """
    while True:
        planetary_system = input("\nInsert the planetary system where your destination is located:\n ")

        for destine in dest.destination.keys():
            if destine.lower() == planetary_system.lower():
                return destine

        if planetary_system not in dest.destination:
            print("Planetary System not found")
            continue



def get_validate_planet(planetary_system):
    """
        Validates the inputted planet, and continues prompting the user until he inputs a valid planet.
        It works by converting the inputted planet
    and every planet of the dictionary dest.destination to lowercase.
        So that we can viably check if it exists in the dictionary dest.destination
    and also putting the name in the right case(whether it should be capitalized or all upper case).

    """
    while True:
        planet = input(f"\nWhat is your destination in the {planetary_system}?\n ")

        # substitutes the probably bad written input by the write writing
        for destine in dest.destination[planetary_system].keys():
            if destine.lower() == planet.lower():
                return destine

        if planet not in dest.destination[planetary_system]:
            print(f"{planet} doesn't exist in the {planetary_system}")
            continue