# Interplanetary Travel Calculator
# Copyright (C) 2026 miltonmeneses30
# Licensed under GNU GPL v3.0. See the LICENSE file for details.

from math import modf

"""
This file is responsible for converting the velocity from every unit to meters
and also have a function, time_conversion, that converts the time
"""

def speed_conversion(speed, unit):
    """
    Converts the velocity from any unit to meters
    """

    match unit:
        case "m/s":
            return speed
        case "km/h":
            return speed / 3.6
        case "mph":
            return speed * 0.44704
        case "km/s":
            return speed * 1000
        case _:
            return False
        


def time_conversion(seconds):
    """
    Converts seconds into the following scheme: years, days, hours, minutes and seconds
    """

    units = {
        "Year" : 0, "Day" : 0,
        "Hour" : 0, "Min" : 0
        }


    for key in units.keys():
        """
        It first converts seconds into years, then into days, hours, and at last, minutes;
        and what remains is put in seconds
        """

        # seconds into unit(could be years, days, hours and minutes)
        time = sec_to_unit(seconds, key)

        # separates the decimal part from the whole number
        decimal, units[key] = modf(time)

        # convert the decimal part from the unit to seconds again
        seconds =  unit_to_sec(key, decimal)

    
    years = units["Year"]
    days = units["Day"]
    hours = units["Hour"]
    minutes = units["Min"]

    return (years, days, hours, minutes, seconds)
        


def unit_to_sec(unit, time):
    """
    Converts year,days, hours or minutes to seconds 
    """
    match unit:
        case "Year":
            return time*(365.2425*24*60*60)
        case "Day":
            return time*(24*60*60)
        case "Hour":
            return time*(60*60)
        case "Min":
            return time*60
        


def sec_to_unit(seconds, unit):
    """
    Converts seconds to year, days, hours or minutes
    """
    match unit:
        case "Year":
            return seconds / (365.2425*24*60*60)
        case "Day":
            return seconds / (24*60*60)
        case "Hour":
            return seconds / (60*60)
        case "Min":
            return seconds / 60
