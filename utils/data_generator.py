import pandas as pd
import numpy as np
from datetime import datetime, timedelta
# Set seed for reproducibility
np.random.seed(42)
# Generate datetime range (hourly data for 90 days)
start_time = datetime(2025, 5, 2, 0, 25, 1, 417182)
timestamps = [start_time + timedelta(hours=i) for i in range(2160)]
# Generate synthetic usage data
ac_usage = np.random.uniform(0.0, 0.3, size=2160)
fridge_usage = np.random.uniform(0.1, 0.15, size=2160)
washing_machine_usage = np.random.choice([0.0, 0.2], size=2160, p=[0.85, 0.15])
lights_usage = np.random.uniform(0.2, 0.9, size=2160)
# Calculate total usage
total_usage = ac_usage + fridge_usage + washing_machine_usage + lights_usage
# Determine weekend status
is_weekend = [1 if pd.Timestamp(t).weekday() >= 5 else 0 for t in timestamps]
# Create DataFrame
df = pd.DataFrame({
    "timestamp": timestamps,
    "ac_usage": ac_usage,
    "fridge_usage": fridge_usage,
    "washing_machine_usage": washing_machine_usage,
    "lights_usage": lights_usage,
    "total_usage": total_usage,
    "is_weekend": is_weekend
})
# Save to CSV
df.to_csv("data/energy_data.csv", index=False)