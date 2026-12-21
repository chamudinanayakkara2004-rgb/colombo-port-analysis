import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("colombo_port_monthly.csv", parse_dates=["month"])
df = df[df["month"].dt.year <= 2025].copy()

df["daily_teu"] = df["total_teu"] / df["month"].dt.days_in_month
year_avg = df.groupby(df["month"].dt.year)["daily_teu"].transform("mean")
df["index"] = df["daily_teu"] / year_avg * 100

df.groupby(df["month"].dt.month)["index"].mean().plot(kind="bar")
plt.axhline(100, color="black", linewidth=1)
plt.title("Average daily volume by month, 2020-2025 (year average = 100)")
plt.xlabel("Month")
plt.ylabel("Index")
plt.tight_layout()
plt.savefig("seasonality.png", dpi=200)
plt.show()