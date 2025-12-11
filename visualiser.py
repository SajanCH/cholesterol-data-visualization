import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------
# 1. Load data from the CSV file
# --------------------------------------------
# Make sure the CSV file is in the same folder OR provide the full path.
df = pd.read_csv("us_cholesterol_males_40_60_2021_2022_expanded.csv")

# --------------------------------------------
# 2. Create x-axis: 50 to 400 with step 5
# --------------------------------------------
x = np.arange(50, 401, 5)

# --------------------------------------------
# 3. Interpolate y values onto the new x-axis
# --------------------------------------------
y = np.interp(x, df["cholesterol_level"], df["population_perc"])

# --------------------------------------------
# 4. Plot the distribution
# --------------------------------------------
plt.figure(figsize=(12, 6))
plt.plot(x, y, linewidth=2)

plt.xlabel("Total Cholesterol Level (mg/dL)", fontsize=12)
plt.ylabel("Percentage of Individuals (%)", fontsize=12)
plt.title("Cholesterol Distribution (Males 40–60, US, 2021–2022)", fontsize=14)
plt.grid(True)

# --------------------------------------------
# 5. Add arrow pointing to cholesterol = 184
# --------------------------------------------
value_184 = float(df[df["cholesterol_level"] == 184]["population_perc"])

plt.annotate(
    "184 mg/dL",
    xy=(184, value_184),
    xytext=(230, value_184 + 5),
    arrowprops=dict(arrowstyle="->", lw=1.5),
    fontsize=12
)

plt.tight_layout()
plt.show()