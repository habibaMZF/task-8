import pandas as pd
import matplotlib.pyplot as plt


data = pd.read_csv("DailyDelhiClimateTrain.csv")


week = data.head(7)


days = week["date"]
temperature = week["meantemp"]


plt.plot(days, temperature, marker='o', linestyle='-')


plt.xlabel("Days")
plt.ylabel("Temperature (°C)")
plt.title("Temperature Variation Over a Week")


plt.xticks(rotation=45)
plt.grid(True)


plt.show()