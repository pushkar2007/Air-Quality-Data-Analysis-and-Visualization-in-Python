import pandas as pd
import matplotlib.pyplot as plt

def linelot():
    cities = {
        "Bangalore": pd.read_csv("Bangalore_AQI_Dataset.csv"),
        "Chennai": pd.read_csv("Chennai_AQI_Dataset.csv"),
        "Delhi": pd.read_csv("Delhi_AQI_Dataset.csv"),
        "Hyderabad": pd.read_csv("Hyderabad_AQI_Dataset.csv"),
        "Mumbai": pd.read_csv("Mumbai_AQI_Dataset.csv")
    }
    for City, df in cities.items():
        df['Date'] = pd.to_datetime(df['Date'])
    aqi = pd.concat(cities.values(), ignore_index=True)
    aqi['year'] = aqi['Date'].dt.year
    aqi = aqi.sort_values(by="Date")

    years = range(2018, 2025)

    for yr in years:
        plt.figure(figsize=(12,6))
        
        for City in cities.keys():
            df_plot = aqi[(aqi['year'] == yr) & (aqi['City'] == City)]
            plt.plot(df_plot['Date'], df_plot['AQI'], label=City)
        
        plt.title(f"AQI Trends for Year {yr}")
        plt.xlabel("Date")
        plt.ylabel("AQI")
        plt.legend()
        plt.tight_layout()
        plt.show()


