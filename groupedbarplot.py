import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def grouped():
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


    df["Year"] = df["Date"].dt.year


    yearly_aqi = df.groupby(["Year", "City"])["AQI"].mean().reset_index()

    plt.figure(figsize=(12, 6))
    sns.barplot(data=yearly_aqi, x="Year", y="AQI", hue="City")

    plt.title("Yearly Average AQI of Indian Cities")
    plt.xlabel("Year")
    plt.ylabel("Average AQI")
    plt.legend(title="City")
    plt.tight_layout()
    plt.show()
