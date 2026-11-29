
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load MOSFET ID-VDS data
file_path = r'
C:\Users\NIRANJAN\Downloads\Electrical Data\Electrical Data\MOSFET_ID_VDS.csv'
df = pd.read_csv(file_path)

# Sort data
df = df.sort_values(['V_GS (V)', 'V_DS (V)'])

# =====================================
# E7: MOSFET Output Characteristics
# =====================================

plt.figure(1, figsize=(10, 6))

for v_gs, group in df.groupby('V_GS (V)'):
    plt.plot(
        group['V_DS (V)'],
        group['I_D (mA)'],
        marker='o',
        linewidth=2,
        label=f'$V_{{GS}}$ = {v_gs} V'
    )

plt.title('MOSFET Output Characteristics ($I_D$ vs $V_{DS}$)')
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)')
plt.ylabel('Drain Current, $I_D$ (mA)')
plt.legend(title='Gate-Source Voltage')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('id_vds.png', dpi=300)


# =====================================
# E8: Output Conductance
# =====================================

plt.figure(2, figsize=(10, 6))

for v_gs, group in df.groupby('V_GS (V)'):

    v_ds = group['V_DS (V)'].to_numpy()
    i_d = group['I_D (mA)'].to_numpy()

    # Calculate output conductance
    gd = np.gradient(i_d, v_ds)

    plt.plot(
        v_ds,
        gd,
        marker='s',
        linestyle='--',
        linewidth=2,
        label=f'$V_{{GS}}$ = {v_gs} V'
    )

plt.title('Output Conductance ($g_d$ vs $V_{DS}$)')
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)')
plt.ylabel('Output Conductance, $g_d$ (mS)')
plt.legend(title='Gate-Source Voltage')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('outconductance.png', dpi=300)


# =====================================
# Calculate Output Resistance
# =====================================

# Select highest gate voltage
highest_vgs = df['V_GS (V)'].max()

group = df[df['V_GS (V)'] == highest_vgs]
group = group.sort_values('V_DS (V)')

v_ds = group['V_DS (V)'].to_numpy()
i_d = group['I_D (mA)'].to_numpy()

gd = np.gradient(i_d, v_ds)

# Select saturation region (last 20% of VDS points)
start = int(0.8 * len(v_ds))
gd_sat = np.mean(gd[start:])

# Output resistance in kOhm
ro = 1 / gd_sat

print("E8: Output Resistance")
print("---------------------")
print(f"Highest VGS = {highest_vgs} V")
print(f"Average gd in saturation = {gd_sat:.4f} mS")
print(f"Output resistance ro = {ro:.2f} kOhm")

plt.show()
