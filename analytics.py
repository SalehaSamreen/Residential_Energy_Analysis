import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def load_energy_data(filepath="data/energy_data.csv"):
    df = pd.read_csv(filepath, parse_dates=['timestamp'])
    return df

def visualize_daily_usage(df):
    df['date'] = df['timestamp'].dt.date
    daily_usage = df.groupby('date')['total_usage'].sum().reset_index()

    fig = plt.figure(figsize=(12, 5))
    sns.lineplot(data=daily_usage, x='date', y='total_usage', marker='o')
    plt.title("Daily Energy Usage Over Time")
    plt.xlabel("Date")
    plt.ylabel("KWh")
    plt.xticks(rotation=45)
    plt.tight_layout()
    return fig

def usage_by_application(df):
    avg_usage = df[['ac_usage', 'fridge_usage', 'washing_machine_usage', 'lights_usage']].mean()

    fig = plt.figure(figsize=(6, 6))
    plt.pie(avg_usage, labels=avg_usage.index, autopct='%1.1f%%', startangle=90)
    plt.title("Average Energy Use by Appliance")
    plt.axis('equal')
    return fig

def hourly_pattern(df):
    df['hour'] = df['timestamp'].dt.hour
    hourly_avg = df.groupby('hour')['total_usage'].mean().reset_index()

    fig, ax = plt.subplots(figsize=(10, 4))
    sns.barplot(data=hourly_avg, x='hour', y='total_usage', ax=ax, palette='viridis')
    ax.set_title("Average Hourly Energy Usage")
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("KWh")
    plt.tight_layout()
    return fig

def load_energy_data():
    df = pd.read_csv("data/energy_data.csv")  # Ensure path is correct
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    return df