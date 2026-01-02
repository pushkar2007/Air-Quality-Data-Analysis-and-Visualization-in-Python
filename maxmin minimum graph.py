import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def maxmin():
    mumbai = pd.read_csv("Mumbai_AQI_Dataset.csv")
    hyderabad = pd.read_csv("Hyderabad_AQI_Dataset.csv")
    delhi = pd.read_csv("Delhi_AQI_Dataset.csv")
    chennai = pd.read_csv("Chennai_AQI_Dataset.csv")
    bangalore = pd.read_csv("Bangalore_AQI_Dataset.csv")

    L = [mumbai,hyderabad,delhi,chennai,bangalore]
    df = pd.concat(L,ignore_index=True)

    summary = df.groupby("City")["AQI"].agg(["max", "min"]).reset_index()


    x = np.arange(len(summary["City"]))

    width = 0.35

    plt.figure(figsize=(8, 5))

    plt.bar(x - width/2, summary["max"], width, label="Max AQI")
    plt.bar(x + width/2, summary["min"], width, label="Min AQI")

    plt.xticks(x, summary["City"])

    plt.ylabel("AQI")
    plt.xlabel("Cities")
    plt.title("Max and Min AQI Over 5 Years for Indian Cities")
    plt.legend()

    plt.tight_layout()
    plt.show()

