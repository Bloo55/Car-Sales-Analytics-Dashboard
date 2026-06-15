import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("CAR DETAILS FROM CAR DEKHO.csv")

# Calculate average price by fuel type
avg_price = df.groupby("fuel")["selling_price"].mean().sort_values(ascending=False)

print(avg_price)

# Create chart
avg_price.plot(kind="bar")

plt.title("Average Selling Price by Fuel Type")
plt.xlabel("Fuel Type")
plt.ylabel("Average Selling Price")
plt.tight_layout()

plt.show()