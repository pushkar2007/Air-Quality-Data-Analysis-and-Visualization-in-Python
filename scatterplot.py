import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
def scatterplot():
    
    mumbai = pd.read_csv("Mumbai_AQI_Dataset.csv")
    hyderabad = pd.read_csv("Hyderabad_AQI_Dataset.csv")
    delhi = pd.read_csv("Delhi_AQI_Dataset.csv")
    chennai = pd.read_csv("Chennai_AQI_Dataset.csv")
    bangalore = pd.read_csv("Bangalore_AQI_Dataset.csv")

    mumbai["City"] = "Mumbai"
    hyderabad["City"] = "Hyderabad"
    delhi["City"] = "Delhi"
    chennai["City"] = "Chennai"
    bangalore["City"] = "Bangalore"

    df = pd.concat([mumbai, hyderabad, delhi, chennai, bangalore], ignore_index=True)

    df["Date"] = pd.to_datetime(df["Date"])

    plt.figure(figsize=(14, 7))
    sns.scatterplot(data=df, x="Date", y="AQI", hue="City", s=20)

    plt.title("Day-by-Day AQI (2018–2024) for Indian Cities", fontsize=14)
    plt.xlabel("Date")
    plt.ylabel("AQI")
    plt.legend(title="City")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
