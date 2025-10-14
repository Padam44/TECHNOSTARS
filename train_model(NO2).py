import pandas as pd
import lightgbm as lgb
import numpy as np
import matplotlib.pyplot as plt

print("Script started...")

# --- 1. Load and Prepare Historical Data ---
try:
    # FIXED: Changed filename to 'data.csv' to match your file
    df = pd.read_csv('data.csv')
except FileNotFoundError:
    print("Error: 'data.csv' not found. Please make sure the file is in your project folder.")
    exit()

df['timestamp'] = pd.to_datetime(df['Date'])
df.set_index('timestamp', inplace=True)
print("Data loaded and prepared.")

# --- 2. Feature Engineering ---
# Create the target variable (what we want to predict: NO2 level 24 hours in the future)
df['NO2_target'] = df['NO2'].shift(-24)

# Create lag features (clues from the past)
df['NO2_lag_24h'] = df['NO2'].shift(24)
df['Temp_lag_24h'] = df['Temperature'].shift(24)

# Create 12-hour rolling average feature
df['NO2_roll_avg_12h'] = df['NO2'].rolling(window=12).mean()

# Create a time feature
df['hour'] = df.index.hour

# Remove rows with missing values that were created by the shift/rolling operations
df.dropna(inplace=True)
print(f"Feature engineering complete. {len(df)} rows of data remaining.")

# Check if we have any data left to train on
if df.empty:
    print("Error: No data left for training after feature engineering. The dataset might be too small.")
    exit()

# --- 3. Model Training ---
features = [
    'NO2',
    'Ozone',
    'Temperature',
    'Wind Speed',
    'NO2_lag_24h',
    'Temp_lag_24h',
    'hour',
    'NO2_roll_avg_12h'
]
target = 'NO2_target'

X = df[features]
y = df[target]

# Initialize and train the LightGBM model
print("Training the prediction model...")
lgbm = lgb.LGBMRegressor(random_state=42)
lgbm.fit(X, y)
print("Model training complete!")

# --- 4. Make Predictions & Plot Forecast ---
predictions = lgbm.predict(X)

results_df = pd.DataFrame({
    'Actual_NO2': y,
    'Predicted_NO2': predictions
}, index=X.index)

plt.figure(figsize=(15, 7))
plt.plot(results_df.index, results_df['Actual_NO2'], label='Actual NO₂', marker='.', linestyle='-')
plt.plot(results_df.index, results_df['Predicted_NO2'], label='Predicted NO₂', marker='.', linestyle='--')
plt.title('Model Performance: Actual vs. Predicted NO₂ Levels')
plt.xlabel('Timestamp')
plt.ylabel('NO₂ Concentration')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
