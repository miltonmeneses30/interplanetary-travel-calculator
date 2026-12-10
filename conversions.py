"""This file is responsible for converting the velocity from every unit to meters
"""

def conversion(speed, unit):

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
        

# TODO add a function that can convert seconds into the folowing scheme: years, days, hours, minutes and seconds