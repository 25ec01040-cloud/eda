

import pandas as pd
file_path = r'C:\Users\NIRANJAN\Downloads\Electrical Data\Electrical Data\MOSFET_ID_VDS.csv'
df= pd.read_csv(file_path)
print(df.head())
print ("2")
print(df.shape)
print("3")
print(df.describe())

