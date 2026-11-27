# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 09:38:26 2025

@author: VK
"""

# boundary layer development on flat surface

import numpy as np
import matplotlib.pyplot as plt

# --- Fluid properties and parameters
nu = 1.5e-5      # kinematic viscosity [m^2/s]
U_inf = 1.0      # free-stream velocity [m/s]
L = 2.0          # plate length [m]

# --- x positions and local Reynolds number
x = np.linspace(1e-4, L, 500)
Re_x = U_inf * x / nu

# --- Velocity boundary layer (Blasius)
delta = 5.0 * x / np.sqrt(Re_x)

# --- Representative Prandtl numbers
Pr_fluids = {
    "Air (Pr≈0.7)": 0.7,
    "Water (Pr≈7)": 7.0,
#    "Liquid metal (Pr≈0.01)": 0.01
}

# --- Plot velocity & thermal boundary layers
plt.figure(figsize=(7,5))
plt.plot(x, delta*1000, 'k-', label='Velocity boundary layer (δ)')

for name, Pr in Pr_fluids.items():
    delta_T = delta * Pr**(-1/3)
    plt.plot(x, delta_T*1000, label=f'Thermal layer δₜ ({name})')

plt.xlabel('x along plate [m]')
plt.ylabel('Boundary layer thickness [mm]')
plt.title('Velocity and Thermal Boundary Layer Development (Laminar Flat Plate)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
