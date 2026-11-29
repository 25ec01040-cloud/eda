
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load CSV file
file_path = r"C:\Users\NIRANJAN\Downloads\Electrical Data\Electrical Data\MOSFET_ID_VGS.csv"
dft = pd.read_csv(file_path)

print("CSV file loaded successfully!")
print(dft.columns)

# 2. Create two graphs side by side
fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))

# 3. Process each VDS group
for v_ds, g in dft.groupby('V_DS (V)'):

    # Sort according to VGS
    g = g.sort_values('V_GS (V)')

    v_gs = g['V_GS (V)'].to_numpy()
    i_d = g['I_D (mA)'].to_numpy()

    # Calculate transconductance
    gm = np.gradient(i_d, v_gs)

    # Find maximum transconductance
    idx_max = np.argmax(gm)

    # Select seven points around maximum gm
    start = max(0, idx_max - 3)
    end = min(len(g), idx_max + 4)

    vgs_window = v_gs[start:end]
    id_window = i_d[start:end]

    # Linear curve fitting
    slope, intercept = np.polyfit(vgs_window, id_window, 1)

    # Calculate threshold voltage
    if slope != 0:
        v_t = -intercept / slope
        print(f"For V_DS = {v_ds} V, Estimated V_T = {v_t:.3f} V")
    else:
        print(f"For V_DS = {v_ds} V, threshold voltage cannot be calculated")

    # Plot ID versus VGS
    ax[0].plot(
        v_gs,
        i_d,
        linewidth=2,
        label=f'$V_{{DS}}$ = {v_ds} V'
    )

    # Plot gm versus VGS
    ax[1].plot(
        v_gs,
        gm,
        linewidth=2,
        label=f'$V_{{DS}}$ = {v_ds} V'
    )

# 4. Transfer characteristics
ax[0].set_title('Transfer Characteristics', fontweight='bold')
ax[0].set_xlabel('$V_{GS}$ (V)')
ax[0].set_ylabel('$I_D$ (mA)')

# 5. Transconductance characteristics
ax[1].set_title('Transconductance Characteristics', fontweight='bold')
ax[1].set_xlabel('$V_{GS}$ (V)')
ax[1].set_ylabel('$g_m$ (mS)')

# 6. Grid and legends
for a in ax:
    a.grid(True, linestyle='--', alpha=0.6)
    a.legend(fontsize=9)

# 7. Adjust layout and save graph
plt.tight_layout()
plt.savefig('gm_transfer.png', dpi=300)

# 8. Display graphs
plt.show()
