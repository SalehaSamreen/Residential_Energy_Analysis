import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from analytics import load_energy_data, hourly_pattern, usage_by_application, visualize_daily_usage
from forecast import forecast_next_n_days

# === Dashboard Header ===
st.set_page_config(page_title="AI Smarthome Console", layout="wide")
st.markdown("<h1 style='text-align:center;'>🏠 AI Smarthome Energy Console</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>Detect • Forecast • Optimize ⚙️</h3>", unsafe_allow_html=True)
st.markdown("---")

# === Load data ===
df = load_energy_data()
df['timestamp'] = pd.to_datetime(df['timestamp'])

# === Metric Cards ===
col1, col2, col3 = st.columns(3)
with col1:
    total_energy = round(df['total_usage'].sum(), 2)
    st.metric("Total Energy Used", f"{total_energy} kWh")
with col2:
    avg_day = round(df.groupby(df['timestamp'].dt.date)['total_usage'].sum().mean(), 2)
    st.metric("Average Daily Usage", f"{avg_day} kWh")
with col3:
    ac_pct = round((df['ac_usage'].sum() / df['total_usage'].sum()) * 100, 1)
    st.metric("AC Usage Contribution", f"{ac_pct}%")

# === Charts Section ===
st.markdown("## 📈 Daily Usage Trend")
st.pyplot(visualize_daily_usage(df))

st.markdown("## 💡 Appliance-wise Energy Usage")
st.pyplot(usage_by_application(df))

st.markdown("## ⏰ Hourly Usage Pattern")
st.pyplot(hourly_pattern(df))

# === Forecast Section ===
st.markdown("---")
st.markdown("## 🔮 Forecast: Energy Usage")
n_days = st.number_input("Enter number of days to forecast:", min_value=1, max_value=60, value=7, step=1)

forecast_df = forecast_next_n_days(df, n_days)
forecast_df.index = range(1, n_days + 1)

# === Display Forecast Table ===
st.markdown("### 📋 Forecast Table")
st.dataframe(forecast_df, use_container_width=True)

# === Forecast Graph ===
st.markdown("### 📊 Forecasted Usage Graph")
fig, ax = plt.subplots()
ax.plot(forecast_df['Date'], forecast_df['Predicted Usage (kWh)'], marker='o', linestyle='-', color='green')
ax.set_xlabel("Date")
ax.set_ylabel("Predicted Usage (kWh)")
ax.set_title(f"Energy Forecast for Next {n_days} Days")
plt.xticks(rotation=45)
st.pyplot(fig)

# === Smart Recommendation ===
st.markdown("### 🔧 Smart Recommendation")
total_forecast_usage = forecast_df['Predicted Usage (kWh)'].sum()

if total_forecast_usage > 100:
    st.error(f"⚠️ Total forecasted usage over next {n_days} days is high: {round(total_forecast_usage, 2)} kWh")
    st.markdown("💡 **Recommendation:** Please consider:")
    st.markdown("- Turning off unused lights")
    st.markdown("- Reducing air conditioner usage")
    st.markdown("- Unplugging idle electronics")
else:
    st.success(f"✅ Forecasted usage is within safe range: {round(total_forecast_usage, 2)} kWh")
    st.markdown("👍 Great job! Your energy usage is under control.")
