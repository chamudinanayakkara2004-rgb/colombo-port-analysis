import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("colombo_port_monthly.csv", parse_dates=["month"])
y = df.set_index("month")["total_teu"]

train, test = y[:-6], y[-6:]

# growth: last 12 training months compared with the 12 before
growth = train[-12:].sum() / train[-24:-12].sum()

forecasts = pd.DataFrame({
    "last_month": train.iloc[-1],
    "average_6_months": train[-6:].mean(),
    "last_year_plus_growth": train[-12:-6].values * growth,
}, index=test.index)

# MAPE: the average percentage error, lower is better
errors = forecasts.sub(test, axis=0).abs().div(test, axis=0).mean() * 100
print(errors.round(1))

ax = y["2024":].plot(label="actual", color="black")
forecasts.plot(ax=ax, linestyle="--")
plt.title("Six-month forecast test (Dec 2025 to May 2026)")
plt.ylabel("TEUs")
plt.legend()
plt.tight_layout()
plt.savefig("forecast.png", dpi=200)
plt.show()