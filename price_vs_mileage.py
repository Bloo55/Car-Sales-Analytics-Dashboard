import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("CAR DETAILS FROM CAR DEKHO.csv")

plt.scatter(df["km_driven"], df["selling_price"])

plt.title("Mileage vs Selling Price")
plt.xlabel("Kilometers Driven")
plt.ylabel("Selling Price")

plt.show()