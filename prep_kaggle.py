import pandas as pd

print("Loading AI4I 2020 Dataset...")
df = pd.read_csv('ai4i2020.csv')

# 1. Convert Kelvin to Celsius and rename
df['temperature'] = df['Air temperature [K]'] - 273.15

# 2. Rename other columns to match our expected schema
df['motor_rpm'] = df['Rotational speed [rpm]']
df['pressure'] = df['Torque [Nm]']

# 3. Add a mock timestamp for the time-series partitioning
df['timestamp'] = pd.date_range(start='2026-04-01', periods=len(df), freq='min')

# Save the pipeline-ready file
df.to_csv('ready_for_gcp.csv', index=False)
print(f"Success! Saved {len(df)} rows to ready_for_gcp.csv")
