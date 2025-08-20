# analysis.py
# Author: 24f2004718@ds.study.iitm.ac.in

import marimo as mo

# --- Cell 1: Import libraries and load dataset ---
import numpy as np
import pandas as pd

# Generate synthetic dataset
np.random.seed(42)
x = np.linspace(0, 10, 100)
y = 2 * x + np.random.normal(0, 2, size=100)
data = pd.DataFrame({"x": x, "y": y})

# --- Cell 2: Slider widget controlling sample size ---
# Data flow: Slider value determines how many points we sample from the dataset
sample_size = mo.ui.slider(10, 100, value=50)

# --- Cell 3: Sample the dataset based on slider ---
# Dependent on: `data` and `sample_size`
sampled_data = data.sample(sample_size.value, random_state=42)

# --- Cell 4: Dynamic Markdown summary ---
# Shows live updates based on the slider
summary_md = mo.md(
    f"### Sampled {sample_size.value} data points\n"
    f"Mean of y: **{sampled_data['y'].mean():.2f}**\n\n"
    + "📊" * (sample_size.value // 10)
)

# --- Cell 5: Plot relationship ---
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.scatter(sampled_data["x"], sampled_data["y"], alpha=0.7, label="Sampled points")
ax.plot(x, 2*x, color="red", label="True line")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()
plot = mo.mpl(fig)

# --- Cell 6: Display UI ---
mo.vstack([sample_size, summary_md, plot])
