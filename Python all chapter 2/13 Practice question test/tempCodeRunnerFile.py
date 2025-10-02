import numpy as np
import matplotlib.pyplot as plt

# Constants
epsilon_0 = 8.854e-12  # Permittivity of free space in F/m

# User input for line charge parameters
lambda_charge = float(input("Enter the linear charge density (lambda) in C/m (e.g., 1e-6): "))  # C/m
L = float(input("Enter the length of the charged line (L) in meters (e.g., 1.0): "))  # meters
x_point = float(input("Enter the x-coordinate of the observation point (x) in meters (e.g., 2.0): "))  # meters
y_point = float(input("Enter the y-coordinate of the observation point (y) in meters (e.g., 2.0): "))  # meters

# Function to calculate the electric field at point (x_point, y_point) due to a charge element dx
def electric_field(x, y, lambda_charge, L):
    # Distance between point and charge element at position x
    r = np.sqrt((x_point - x)**2 + (y_point)**2)
    
    # Electric field due to a line charge
    E = (1 / (4 * np.pi * epsilon_0)) * (lambda_charge / r**2)
    
    # Calculate the directional components (unit vector in the r direction)
    Ex = E * (x_point - x) / r
    Ey = E * y_point / r
    
    return Ex, Ey

# Numerical Integration using the Trapezoidal Rule
N = 1000  # Number of segments for the line charge
x_values = np.linspace(-L/2, L/2, N)  # Line charge positions along x-axis

Ex_total = 0  # Total electric field in the x-direction
Ey_total = 0  # Total electric field in the y-direction

# Perform the integration over the line charge
for i in range(1, N):
    # Electric field at the current position
    Ex, Ey = electric_field(x_values[i], 0, lambda_charge, L)
    
    # Trapezoidal integration (adding electric field contribution)
    Ex_total += Ex
    Ey_total += Ey

# Multiply by the width of each segment (dx)
dx = x_values[1] - x_values[0]
Ex_total *= dx
Ey_total *= dx

# Display the total electric field components
print(f"\nTotal Electric Field at ({x_point}, {y_point}):")
print(f"Ex = {Ex_total:.2e} N/C (Electric field in x-direction)")
print(f"Ey = {Ey_total:.2e} N/C (Electric field in y-direction)")

# Plot the electric field components along the x-axis
plt.figure(figsize=(8, 6))
plt.plot(x_values, [electric_field(x, 0, lambda_charge, L)[0] for x in x_values], label='Ex (Electric field in x)', color='red')
plt.plot(x_values, [electric_field(x, 0, lambda_charge, L)[1] for x in x_values], label='Ey (Electric field in y)', color='blue')
plt.title('Electric Field Components Due to Charged Line')
plt.xlabel('Position along x-axis (meters)')
plt.ylabel('Electric Field (N/C)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
