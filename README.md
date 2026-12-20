# Interplanetary Travel Calculator

A Python command-line application that estimates the time required to travel from Earth to a selected planet, based on a user-defined velocity.

## Features

- Accepts velocity in four different units: m/s, km/h, mph and km/s.
- Converts the entered velocity into meters per second.
- Allows users to select a planetary system and a destination.
- Displays estimated distances in meters, kilometers, miles, astronomical units (AU) and light-years.
- Calculates the estimated travel time.
- Converts the result from seconds into years, days, hours, minutes and seconds.
- Validates user input and provides feedback in the terminal.
- Includes terminal display effects to make the interaction more engaging.

## Supported Destinations

The application currently includes five planetary systems:

- **Solar System:** Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus and Neptune.
- **TRAPPIST-1 System:** TRAPPIST-1 b, c, d, e, f, g and h.
- **Proxima Centauri System:** Proxima Centauri b and d.
- **Kepler-11 System:** Kepler-11 b, c, d, e, f and g.
- **55 Cancri A System:** 55 Cancri e, b, c, f and d.

## How It Works

The application asks the user to enter a travel velocity and select a destination.

The velocity is converted into meters per second, and the selected destination's estimated distance is retrieved in meters.

The travel time is calculated using the following formula:

Travel time = Distance ÷ Speed

Where:

- (t) represents travel time in seconds.
- (d) represents distance in meters.
- (v) represents velocity in meters per second.

Finally, the result is converted into years, days, hours, minutes and seconds.

## Project Structure

| File              | Responsibility                                    |
| ----------------- | ------------------------------------------------- |
| `main.py`         | Coordinates the execution of the application.     |
| `validation.py`   | Handles and validates user input.                 |
| `conversions.py`  | Converts velocity and time units.                 |
| `calculations.py` | Calculates the estimated travel time.             |
| `destinations.py` | Stores planetary systems and their distance data. |
| `display.py`      | Handles terminal output and display effects.      |

## Requirements

- Python 3.10 or newer.
- No external packages are required.

## Running the Application

1. Clone the repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd interplanetary-travel-calculator
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Distance Data and Methodology

The distances stored in `destinations.py` are estimates calculated using astronomical data and simplified orbital models.

### Solar System

The Solar System values represent approximate average distances between Earth and each planet, rather than the planets' average distances from the Sun.

These estimates are based on planetary orbital geometry. Orbital parameters such as semi-major axes, eccentricities and inclinations are available from NASA's Jet Propulsion Laboratory (JPL).

### Exoplanetary Systems

For the exoplanetary systems, the estimated distance is calculated by adding the distance from Earth to the host star to the planet's semi-major axis:

Earth-to-planet distance ≈ Earth-to-star distance + Planet's average distance from its host sta


The host-star distance is converted into astronomical units before adding the planet's orbital semi-major axis.

This is a simplified approximation. It does not account for the planet's precise orbital position or orientation relative to Earth.

The astronomical parameters were obtained from selected entries in the NASA Exoplanet Archive and NASA's Exoplanet Catalog.

## Assumptions and Limitations

This application uses a simplified mathematical model and assumes that the spacecraft travels at a constant velocity throughout the entire journey.

It does not account for:

- Acceleration or deceleration.
- Gravitational effects.
- Orbital mechanics or trajectory changes.
- Fuel consumption or propulsion limitations.
- Relativistic effects.

The destination distances are approximations, not exact real-time measurements. The astronomical data is stored locally and is not updated automatically.

Consequently, the calculated travel times are theoretical estimates and should not be interpreted as realistic mission durations.

## Data Sources

- [NASA/JPL — Approximate Positions of the Planets](https://ssd.jpl.nasa.gov/planets/approx_pos.html)
- [NASA — Planet Sizes and Locations in Our Solar System](https://science.nasa.gov/solar-system/planet-sizes-and-locations-in-our-solar-system/)
- [NASA Exoplanet Archive — TRAPPIST-1](https://exoplanetarchive.ipac.caltech.edu/overview/TRAPPIST-1)
- [NASA Exoplanet Archive — Proxima Centauri](https://exoplanetarchive.ipac.caltech.edu/overview/Proxima)
- [NASA Exoplanet Archive — Kepler-11](https://exoplanetarchive.ipac.caltech.edu/overview/kepler11)
- [NASA Exoplanet Archive — 55 Cancri](https://exoplanetarchive.ipac.caltech.edu/overview/55%20cancri%20e)

## License

GNU General Public License v3.0 (GPL-3.0).
See the LICENSE file for details.