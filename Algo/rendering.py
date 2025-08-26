from vpython import *
import math

# Set up the scene
scene = canvas(title='Interactive 3D Solar System (Top-Down View)',
               width=800, height=600,
               center=vector(0, 0, 0),
               background=color.black)

# *** Set the camera for a top-down view ***
# Place the camera above the solar system and point it downwards.
scene.camera.pos = vector(0, 20, 0)   # 20 units above the origin along y-axis
scene.camera.axis = vector(0, -20, 0) # Looking straight down toward the origin
scene.up = vector(0, 0, 1)            # Define "up" in the scene as the positive z-direction

# Create the Sun
sun = sphere(pos=vector(0, 0, 0), radius=2, color=color.yellow, emissive=True)
# Add a light source at the Sun's position
local_light(pos=vector(0, 0, 0), color=color.white)

# Define planet parameters: name, radius, orbit radius, color, and angular speed.
planet_data = [
    {'name': 'Mercury', 'radius': 0.2, 'orbit_radius': 3, 'color': color.gray(0.5), 'orbit_speed': 0.03},
    {'name': 'Venus',   'radius': 0.3, 'orbit_radius': 4, 'color': color.orange,      'orbit_speed': 0.02},
    {'name': 'Earth',   'radius': 0.35,'orbit_radius': 5, 'color': color.blue,        'orbit_speed': 0.015},
    {'name': 'Mars',    'radius': 0.25,'orbit_radius': 6, 'color': color.red,         'orbit_speed': 0.012},
    # Add more planets as desired.
]

# Create lists to hold planet objects and their orbital rings
planets = []
orbits = []

# Create each planet and its orbital ring
for pdata in planet_data:
    # Create the planet with a visible trail
    planet = sphere(pos=vector(pdata['orbit_radius'], 0, 0),
                    radius=pdata['radius'],
                    color=pdata['color'],
                    make_trail=True,        # Trail shows the orbital path
                    trail_color=pdata['color'],
                    retain=150)             # Number of trail points to retain
    # Store orbit parameters in the planet object
    planet.orbit_radius = pdata['orbit_radius']
    planet.orbit_speed = pdata['orbit_speed']
    planet.theta = 0  # Initial angle in radians
    planets.append(planet)
    
    # Draw the orbital ring (a thin circle in the xz-plane)
    orbit_ring = ring(pos=vector(0, 0, 0),
                      axis=vector(0, 1, 0),  # Normal to the xz-plane (vertical)
                      radius=pdata['orbit_radius'],
                      thickness=0.01,
                      color=color.white)
    orbits.append(orbit_ring)

# Simulation parameters
dt = 0.01  # Time step

# Animation loop
while True:
    rate(100)  # 100 iterations per second
    for planet in planets:
        # Update the angle based on the planet's orbit speed
        planet.theta += planet.orbit_speed
        # Calculate the new position on a circular orbit in the xz-plane
        planet.pos = vector(planet.orbit_radius * cos(planet.theta),
                            0,
                            planet.orbit_radius * sin(planet.theta))
