# Interplanetary Travel Calculator
# Copyright (C) 2026 miltonmeneses30
# Licensed under GNU GPL v3.0. See the LICENSE file for details.

"""
This file contains functions responsible for displaying information in the terminal.
"""

import time


def slow_print(delay_seconds):
    """
    Prints a sequence of messages with a delay between them.
    """
    messages = ["Starting calculation...", "Checking velocity...", "Checking distance...", "Calculating travel time...",
        "Converting seconds...", "Calculating years...", "Calculating days...", "Finished!"]
    
    for message in messages:
        print(message)
        time.sleep(delay_seconds)

    print()



def display_destination(destination, planet):
    """
    Displays the destination in different units
    """
    message_unit = {
            "light-years" : "ly",
            "AU(Astronomical Units)" : "AU",
            "miles" : "mi",
            "km" : "km",
            "m": "m"
        }

    print(f"\nThe distance from Earth to {planet} is approximately:")

    for message, unit in message_unit.items():
        if unit == "AU":
            print(f" {destination[unit]:_.2f} {message}")
            continue

        print(f" {destination[unit]:_} {message}")

    print()
    time.sleep(5)



def display_time(time):
    """
    displays the given time (already separated in years, days, hours, minutes and seconds)
    and displays it in one string
    """
    years, days, hours, minutes, seconds = time

    print(f"{years:.0f} years, {days:.0f} days, {hours:.0f} hours, {minutes:.0f} minutes, {seconds:.2f} seconds\n")