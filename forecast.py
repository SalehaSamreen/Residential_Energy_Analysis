import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np
from datetime import timedelta

def forecast_next_n_days(df, n_days):
    # Ensure timestamp is in datetime format
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Group by day and calculate total daily usage
    df_daily = df.groupby(df['timestamp'].dt.date)['total_usage'].sum().reset_index()
    df_daily.columns = ['Date', 'total_usage']

    # Convert dates to ordinal (numerical format for regression)
    df_daily['DateOrdinal'] = pd.to_datetime(df_daily['Date']).map(pd.Timestamp.toordinal)

    # Prepare training data
    X = df_daily[['DateOrdinal']]
    y = df_daily['total_usage']

    # Train linear regression model
    model = LinearRegression()
    model.fit(X, y)

    # Predict for the next n_days
    last_date = pd.to_datetime(df_daily['Date'].max())
    future_dates = [last_date + timedelta(days=i) for i in range(1, n_days + 1)]
    future_ordinals = [[d.toordinal()] for d in future_dates]
    predictions = model.predict(future_ordinals)

    # Create forecast dataframe
    forecast_df = pd.DataFrame({
        'Date': future_dates,
        'Predicted Usage (kWh)': np.round(predictions, 2)
    })

    return forecast_df
