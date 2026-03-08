import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("airline-passengers.csv")

print(df.head())

# Convert Month column to date
df["Month"] = pd.to_datetime(df["Month"])

# Plot passengers over time
plt.figure(figsize=(10,5))
plt.plot(df["Month"], df["Passengers"])
plt.title("Airline Passengers Over Time")
plt.xlabel("Year")
plt.ylabel("Passengers")
plt.show()

# Moving average
df["MA_12"] = df["Passengers"].rolling(window=12).mean()

plt.figure(figsize=(10,5))
plt.plot(df["Month"], df["Passengers"], label="Actual")
plt.plot(df["Month"], df["MA_12"], label="12-Month Moving Average")
plt.legend()
plt.title("Moving Average Trend")
plt.show()