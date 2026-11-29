
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the diode data
file_path = r"C:\Users\NIRANJAN\Downloads\Electrical Data\Electrical Data\Diode_IV_Temperature.csv"
df = pd.read_csv(file_path)

# Plot diode characteristics for different temperatures
plt.figure(figsize=(10, 6))

for temp, data in df.groupby('T (C)'):
    plt.plot(data['V (V)'], data['I (mA)'],
             marker='o', label=str(temp) + ' C')

# Give title and axis labels
plt.title('Diode I-V Characteristics')
plt.xlabel('Voltage (V)')
plt.ylabel('Current (mA)')

# Add legend and grid
plt.legend(title='Temperature')
plt.grid(True)

# Save and display the graph
plt.tight_layout()
plt.savefig('diode_characteristics.png', dpi=350)
plt.show()

