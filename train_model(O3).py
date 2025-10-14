import pandas as pd
import lightgbm as lgb
import numpy as np
import matplotlib.pyplot as plt

print("Ozone (O3) Forecasting Script started...")

# --- 1. Load and Prepare Historical Data ---
try:
    # We use the same data file
    df = pd.read_csv('data.csv')
except FileNotFoundError:
    print("Error: 'data.csv' not found. Please make sure the file is in your project folder.")
    exit()

df['timestamp'] = pd.to_datetime(df['Date'])
df.set_index('timestamp', inplace=True)
print("Data loaded and prepared.")

# --- 2. Feature Engineering (for O3) ---
# CHANGED: The target variable is now O3, 24 hours in the future.
df['O3_target'] = df['Ozone'].shift(-24)

# Create lag features (clues from the past)
df['O3_lag_24h'] = df['Ozone'].shift(24) # CHANGED: Lag feature is for Ozone
df['Temp_lag_24h'] = df['Temperature'].shift(24)

# Create 12-hour rolling average feature
df['O3_roll_avg_12h'] = df['Ozone'].rolling(window=12).mean() # CHANGED: Rolling average is for Ozone

# Create a time feature
df['hour'] = df.index.hour

# Remove rows with missing values that were created by the shift/rolling operations
df.dropna(inplace=True)
print(f"Feature engineering complete. {len(df)} rows of data remaining.")

# Check if we have any data left to train on
if df.empty:
    print("Error: No data left for training after feature engineering. The dataset might be too small.")
    exit()

# --- 3. Model Training (for O3) ---
# CHANGED: Features list now uses O3 lag and rolling average. NO2 is kept as a feature because it influences Ozone formation.
features = [
    'NO2',
    'Ozone',
    'Temperature',
    'Wind Speed',
    'O3_lag_24h',
    'Temp_lag_24h',
    'hour',
    'O3_roll_avg_12h'
]
target = 'O3_target' # CHANGED: Target is O3

X = df[features]
y = df[target]

# Initialize and train the LightGBM model
print("Training the O3 prediction model...")
lgbm = lgb.LGBMRegressor(random_state=42)
lgbm.fit(X, y)
print("Model training complete!")

# --- 4. Make Predictions & Plot Forecast (for O3) ---
predictions = lgbm.predict(X)

# CHANGED: DataFrame now holds O3 results
results_df = pd.DataFrame({
    'Actual_O3': y,
    'Predicted_O3': predictions
}, index=X.index)

plt.figure(figsize=(15, 7))
# CHANGED: Plotting O3 data
plt.plot(results_df.index, results_df['Actual_O3'], label='Actual O₃', marker='.', linestyle='-')
plt.plot(results_df.index, results_df['Predicted_O3'], label='Predicted O₃', marker='.', linestyle='--')

# CHANGED: Plot titles and labels
plt.title('Model Performance: Actual vs. Predicted O₃ Levels')
plt.xlabel('Timestamp')
plt.ylabel('O₃ Concentration')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
