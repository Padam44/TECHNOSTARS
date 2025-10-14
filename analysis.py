import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Load Data ---
try:
    # FIXED: Changed filename to 'data.csv'
    df = pd.read_csv('data.csv')
except FileNotFoundError:
    print("Error: 'data.csv' not found. Please make sure the file is in your project folder.")
    exit()

# --- 2. Prepare Data ---
df['timestamp'] = pd.to_datetime(df['Date'])
df.set_index('timestamp', inplace=True)

# --- You can change the date here ---
date_to_plot = '2020-01-15'
# ------------------------------------

# --- 3. Select Data for Plotting ---
try:
    single_day_data = df.loc[date_to_plot]
except KeyError:
    print(f"Error: The date '{date_to_plot}' was not found in the dataset.")
    exit()

# --- 4. Plotting Section ---
plt.figure(figsize=(12, 6))
plt.plot(single_day_data.index, single_day_data['NO2'], label='NO₂', marker='o')
plt.plot(single_day_data.index, single_day_data['Ozone'], label='Ozone', marker='o')

plt.title(f'NO₂ and Ozone Levels on {date_to_plot}')
plt.xlabel('Time of Day')
plt.ylabel('Concentration')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

