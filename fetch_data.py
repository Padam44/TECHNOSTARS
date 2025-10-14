import pandas as pd
import os
import matplotlib.pyplot as plt

def plot_air_quality_report(latest_data, city_name):
    """
    Creates and displays a bar chart specifically for NO₂ and O₃ data.
    """
    # Define the specific pollutants to plot
    pollutants = ['NO2', 'O3']
    
    # Get the values, defaulting to 0 if a pollutant is missing
    values = [latest_data.get(p, 0) for p in pollutants]
    
    # Create the plot with a size appropriate for two bars
    plt.figure(figsize=(8, 6))
    plt.bar(pollutants, values, color=['#ff7f0e', '#2ca02c'])
    
    # Add titles and labels for clarity
    plt.title(f'Latest NO₂ and O₃ Levels in {city_name.title()}', fontsize=16)
    plt.ylabel('Concentration Values', fontsize=12)
    plt.xlabel('Pollutants', fontsize=12)
    
    # Add the value on top of each bar for easy reading
    for i, value in enumerate(values):
        plt.text(i, value + 0.5, f'{value:.2f}', ha='center', va='bottom')
        
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    # Display the plot in a new window
    plt.show()

def load_city_data_from_file(city_name):
    """
    Loads air quality data and returns the most recent data point.
    """
    clean_city_name = city_name.strip().lower()
    filename = f"{clean_city_name}_data.csv"
    
    try:
        df_local = pd.read_csv(filename)
        latest_data = df_local.iloc[-1]
        print("\n✅ Data successfully loaded from local file!")
        return latest_data

    except FileNotFoundError:
        print(f"\n❌ FATAL ERROR: The script could not find the file named '{filename}'.")
        current_files_in_folder = os.listdir('.')
        print("\nFiles I found in the current directory:")
        if not current_files_in_folder:
            print("- (This folder is empty)")
        else:
            for f in current_files_in_folder:
                print(f"- {f}")
        print("\nPlease check that your file is in this folder and the name is correct.")
        return None

# --- Main Interactive Loop ---
if __name__ == "__main__":
    while True:
        city = input("Enter the city name to analyze (or type 'exit' to quit): ")
        if city.lower() == 'exit':
            print("Exiting the program.")
            break
            
        latest_city_data = load_city_data_from_file(city)

        if latest_city_data is not None:
            # --- 1. Print the full Text Report ---
            display_data = {
                'City': f"{city.title()}",
                'AQI': latest_city_data.get('AQI', 'N/A'),
                'PM2.5': latest_city_data.get('PM2.5'),
                'NO2': latest_city_data.get('NO2'),
                'O3': latest_city_data.get('O3'),
                'CO': latest_city_data.get('CO'),
                'SO2': latest_city_data.get('SO2'),
                'Last Updated': latest_city_data.get('Date', 'N/A')
            }
            display_df = pd.DataFrame([display_data])
            print("\n--- Air Quality Report ---")
            print(display_df.to_string(index=False))
            print("-" * 30)

            # --- 2. Show the focused NO₂ and O₃ Plot ---
            print("\n📊 Generating plot for NO₂ and O₃...")
            plot_air_quality_report(latest_city_data, city)