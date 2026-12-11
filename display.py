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