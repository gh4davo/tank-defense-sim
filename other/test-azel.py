import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

# Log data: drone positions (x, y, z) from game_logs(28).txt
drone_positions = [
    (41.283, 72.702, 49.730),
    (41.230, 72.614, 49.701),
    (41.176, 72.525, 49.670),
    (41.121, 72.436, 49.639),
    (41.066, 72.346, 49.607),
    (41.011, 72.257, 49.574),
    (40.956, 72.167, 49.540),
    (40.899, 72.078, 49.505),
    (40.842, 71.988, 49.470),
    (40.785, 71.898, 49.434),
    (40.728, 71.808, 49.398),
    (40.671, 71.717, 49.361),
    (40.613, 71.627, 49.323),
    (40.555, 71.537, 49.286),
    (40.496, 71.446, 49.247),
    (40.438, 71.356, 49.209),
    (40.379, 71.266, 49.170)
]

# Turret position (assumed from tank at -30, ~1.35, 0 + offset 0, 2, 0)
turret_pos = (-30, 3.35, 0)

# Logged azimuth and elevation (first frame)
logged_azimuth = 0.609  # radians (~35°)
logged_elevation = 0.685  # radians (~39°)

# Expected azimuth
expected_azimuth = np.arctan2(71.283, 49.730)  # ~0.961 radians (~55°)

# Convert azimuth/elevation to direction vector
def az_el_to_vector(azimuth, elevation):
    x = np.cos(elevation) * np.sin(azimuth)
    y = np.sin(elevation)
    z = np.cos(elevation) * np.cos(azimuth)
    return np.array([x, y, z])

logged_vector = az_el_to_vector(logged_azimuth, logged_elevation)
expected_vector = az_el_to_vector(expected_azimuth, logged_elevation)

# Plot
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Drone path
drone_x, drone_y, drone_z = zip(*drone_positions)
ax.plot(drone_x, drone_y, drone_z, 'b-', label='Drone Path')
ax.scatter(drone_x[0], drone_y[0], drone_z[0], c='blue', label='Drone Start')
ax.scatter(drone_x[-1], drone_y[-1], drone_z[-1], c='cyan', label='Drone End')

# Turret position
ax.scatter([turret_pos[0]], [turret_pos[1]], [turret_pos[2]], c='red', label='Turret')

# Turret direction (logged)
scale = 20  # Length for visibility
logged_end = np.array(turret_pos) + logged_vector * scale
ax.plot([turret_pos[0], logged_end[0]], [turret_pos[1], logged_end[1]], [turret_pos[2], logged_end[2]], 'r--', label='Logged Direction')

# Turret direction (expected)
expected_end = np.array(turret_pos) + expected_vector * scale
ax.plot([turret_pos[0], expected_end[0]], [turret_pos[1], expected_end[1]], [turret_pos[2], expected_end[2]], 'g--', label='Expected Direction')

# Labels and settings
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.legend()
ax.set_title('Drone and Turret Tracking in 3D')
plt.show()
