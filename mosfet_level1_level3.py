
import numpy as np
import matplotlib.pyplot as plt

# Given constants
q = 1.602e-19
eps0 = 8.854e-14
eps_si = 11.7 * eps0
eps_ox = 3.9 * eps0
k = 1.38e-23
T = 300
ni = 1.5e10

# MOSFET parameters
tox = 10e-7
NA = 1e16
Qf = 1e12
W = 4e-4
L = 0.18e-4
mu_n = 400
Phi_m = 4.1
chi_si = 4.05
Eg = 1.12

# Calculate threshold voltage
Vt_thermal = (k * T) / q
Cox = eps_ox / tox
phi_F = Vt_thermal * np.log(NA / ni)

Phi_s = chi_si + Eg / 2 + phi_F
Phi_ms = Phi_m - Phi_s

V_FB = Phi_ms - (Qf * q) / Cox
gamma = np.sqrt(2 * q * eps_si * NA) / Cox

V_T = V_FB + 2 * phi_F + gamma * np.sqrt(2 * phi_F)

# Level 3 parameter
alpha = 1 + gamma / (2 * np.sqrt(2 * phi_F))

print("Threshold voltage =", round(V_T, 3), "V")
print("Alpha =", round(alpha, 3))

# Voltage values
V_GS_list = [1, 2, 3]
V_DS = np.linspace(0, 4, 400)

beta = mu_n * Cox * (W / L)

# Function to calculate drain current
def calculate_current(level):

    currents = []

    for V_GS in V_GS_list:

        ID = []

        for vds in V_DS:

            if V_GS <= V_T:
                current = 0

            else:
                if level == 1:
                    vds_sat = V_GS - V_T

                    if vds < vds_sat:
                        current = beta * ((V_GS - V_T) * vds - vds**2 / 2)
                    else:
                        current = 0.5 * beta * (V_GS - V_T)**2

                else:
                    vds_sat = (V_GS - V_T) / alpha

                    if vds < vds_sat:
                        current = beta * ((V_GS - V_T) * vds - alpha * vds**2 / 2)
                    else:
                        current = 0.5 * beta * (V_GS - V_T)**2 / alpha

            ID.append(current * 1000)

        currents.append(ID)

    return currents


# Calculate Level 1 and Level 3 currents
ID_level1 = calculate_current(1)
ID_level3 = calculate_current(3)

# Plot both characteristics
fig, ax = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

for i, vgs in enumerate(V_GS_list):
    ax[0].plot(V_DS, ID_level1[i], label=f'VGS = {vgs} V')
    ax[1].plot(V_DS, ID_level3[i], label=f'VGS = {vgs} V')

ax[0].set_title('MOSFET Level 1 Model')
ax[1].set_title('MOSFET Level 3 Model')

for a in ax:
    a.set_xlabel('VDS (V)')
    a.set_ylabel('ID (mA)')
    a.grid(True)
    a.legend()

plt.tight_layout()
plt.savefig('mosfet_iv_characteristics.png', dpi=350)
plt.show()
