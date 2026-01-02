import seaborn as sns
import matplotlib.pyplot as plt

def world():
    countries = ["Bangladesh", "Pakistan", "India", "Tajikistan", "DR Congo"]
    aqi = [79.9, 73.7, 54.4, 49 , 40.8]

    plt.figure(figsize=(10, 5))
    sns.barplot(x=countries, y=aqi)

    plt.xlabel("Country")
    plt.ylabel("AQI")
    plt.title("AQI of Different Countries in 2024")
    plt.show()
