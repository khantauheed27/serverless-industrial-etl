import pandas as pd

data = {
    'timestamp': ['2026-04-02 10:00:00', '2026-04-02 10:05:00', '2026-04-02 10:10:00'],
    'temperature': [25.5, None, 200.0], # Normal, Missing, Outlier
    'pressure': [101.3, 102.1, 100.9],
    'motor_rpm': [1500, 1550, 1400]
}

df = pd.DataFrame(data)
df.to_csv('sample_data/raw_sensor_data.csv', index=False)
print("Dirty test data generated in sample_data/raw_sensor_data.csv")