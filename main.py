# Interplanetary Travel Calculator
# Copyright (C) 2026 miltonmeneses30
# Licensed under GNU GPL v3.0. See the LICENSE file for details.

import conversions as convert
import destinations as dest
import validation as val
import calculations as cal
import display as dis
import time as clock

def main():
    """
    Input: Velocity and Distance
    Output: Time
    """

    # inputs for the velocity and validates it
    speed = val.get_validate_velocity()

    # Inputs for the planetary system and validates it
    planetary_system = val.get_validate_planetary_system()

    # Inputs for the planet and validates it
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


    print("Estimated travel time:")
    clock.sleep(1)

    # converts the time in this format: "30 years, 340 days, 20 hours, 5 minutes and 43 seconds"
    converted_time = convert.time_conversion(time)

    # Displays the time
    dis.display_time(converted_time)


if __name__ == "__main__":
    main()
