#imports
import numpy as np
import matplotlib.pyplot as plt

# into
def projectile_motion_calculator():
    print("-----------------------WELCOME TO THE PROJECTILE MOTION CALCULATOR!-----------------------")

    # function defentitions

        # Basic display function
    
    def collect_user_input():
        """Collect and validate the projectile's initial conditions."""
        initial_velocity = float(input("Initial velocity (m/s): "))
        angle = float(input("Launch angle (degrees): "))
        acceleration = float(input("Acceleration (m/s^2) It must be negative: "))
        initial_height = float(input("Initial height (m): "))
        
        # Ask the user if they want to include air resistance plus validation
        
        air_resistance = input("Include air resistance? (y/n): ").strip().lower() == "y"

        if air_resistance:
            drag_coefficient = float(input("Drag coefficient (e.g., 0.47 for a sphere): "))
            air_density = float(input("Air density (kg/m^3): "))
            cross_sectional_area = float(input("Cross-sectional area (m^2): "))
            mass = float(input("Mass of the projectile (kg): "))
            if drag_coefficient < 0 or air_density < 0 or cross_sectional_area < 0 or mass <= 0:
                raise ValueError(
                    "Drag coefficient, air density, cross-sectional area, and mass must be non-negative."
                )
        else:
            drag_coefficient = 0
            mass = 0
            air_density = 0
            cross_sectional_area = 0


        # Validate the inputs
        if initial_velocity < 0 or acceleration >= 0 or initial_height < 0:
            raise ValueError(
            "Velocity and height must be non-negative, "
            "and acceleration must be negative."
    )
        return initial_velocity, angle, acceleration, initial_height, air_resistance, drag_coefficient, air_density, cross_sectional_area, mass
    


    def calculate_trajectory(initial_velocity, angle, acceleration, initial_height, air_resistance, drag_coefficient, air_density, cross_sectional_area, mass):
        '''Calculate the trajectory of the projectile based on the initial conditions."""'''
        # convert angle to radians
        angle_rad = np.radians(angle)
        #initial velocity components
        v_x = initial_velocity * np.cos(angle_rad)
        v_y = initial_velocity * np.sin(angle_rad)
        #initial position
        x = 0
        y = initial_height
        #initial time
        t = 0
        #time increment
        dt = 0.01  # seconds

        if air_resistance:
            # Calculate the trajectory with air resistance
            positions = []
            while y >= 0:
                # Calculate the drag force
                drag_force = 0.5 * drag_coefficient * air_density * cross_sectional_area * (v_x**2 + v_y**2)
                # Update velocities considering drag
                v_x -= (drag_force / mass) * dt * (v_x / np.sqrt(v_x**2 + v_y**2))
                v_y += acceleration * dt - (drag_force / mass) * dt * (v_y / np.sqrt(v_x**2 + v_y**2))
                # Update positions
                x += v_x * dt
                y += v_y * dt
                t += dt
                positions.append((x, y))

        
        else:
            # Calculate the trajectory without air resistance
            positions = []
            while y >= 0:
                x += v_x * dt
                y += v_y * dt
                v_y += acceleration * dt
                t += dt
                positions.append((x, y))

        # Convert positions to numpy array for easier plotting
        positions = np.array(positions)
        return positions

    def plot_trajectory(positions):
        """Plot the trajectory of the projectile."""

        plt.figure(figsize=(10, 5))
        plt.plot(positions[:, 0], positions[:, 1])      
        plt.title("Projectile Motion Trajectory")
        plt.xlabel("Distance (m)")
        plt.ylabel("Height (m)")
        plt.grid()
        plt.show()

    
    inputs = collect_user_input()
    positions = calculate_trajectory(*inputs)
    plot_trajectory(positions)
projectile_motion_calculator()
