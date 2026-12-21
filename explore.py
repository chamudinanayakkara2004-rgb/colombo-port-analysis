import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("colombo_port_monthly.csv", parse_dates=["month"])
df.plot(x="month", y=["total_teu", "transshipment_teu", "domestic_teu"])
plt.title("Port of Colombo monthly container throughput")
plt.ylabel("TEUs")
plt.tight_layout()
plt.savefig("throughput.png", dpi=200)
plt.show()
