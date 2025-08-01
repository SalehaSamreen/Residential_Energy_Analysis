import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
df = pd.read_csv("data/energy_data.csv", parse_dates=['timestamp'])

# Create daily total usage
df['date'] = df['timestamp'].dt.date
daily_usage = df.groupby('date')['total_usage'].sum().reset_index()

# Create feature: day number
daily_usage['day_num'] = np.arange(len(daily_usage))
X = daily_usage[['day_num']]
y = daily_usage['total_usage']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "models/linear_model.pkl")
print("✅ Model saved to models/linear_model.pkl")
