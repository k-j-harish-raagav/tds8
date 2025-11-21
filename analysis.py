# analysis.py
# Data Scientist: 24f2008074@ds.study.iitm.ac.in

import marimo as mo
import pandas as pd
import numpy as np

# Cell 1: Data Initialization and Setup
# This cell initializes the raw, synthetic dataset.
# The 'df' variable from this cell is a dependency for Cell 3.
df = pd.DataFrame({
    'x_data': np.linspace(0, 10, 100),
    'base_y': np.random.normal(5, 1, 100) + np.linspace(0, 5, 100)
})

# Cell 2: Interactive Widget Definition
# This cell defines an interactive slider widget.
# The 'influence_slider.value' variable from this cell is a dependency for Cell 3 and Cell 4 (Dynamic Markdown).
influence_slider = mo.ui.slider(
    start=0, 
    stop=2, 
    step=0.1, 
    value=1.0, 
    label="Linear Influence Factor (Slope Multiplier)"
)

# Display the widget and its current value
mo.md(f"### ⚙️ Adjust Linear Influence: **{influence_slider.value:.1f}**")

# Cell 3: Data Transformation based on Widget State
# This cell is dependent on:
# 1. 'df' (from Cell 1) for the base data.
# 2. 'influence_slider.value' (from Cell 2) for the multiplier.
# It calculates the 'transformed_data' variable, which is a dependency for Cell 4 (Visualization).
adjusted_y = df['base_y'] * influence_slider.value
transformed_data = df.assign(
    adjusted_y=adjusted_y
)

# Two cells with variable dependencies: Cell 3 depends on Cell 1 (df) and Cell 2 (slider value).

# Cell 4: Visualization and Dynamic Documentation
# This cell is dependent on:
# 1. 'transformed_data' (from Cell 3) for the scatter plot.
# 2. 'influence_slider.value' (from Cell 2) for the dynamic text.
chart = mo.mpl.figure(figsize=(8, 4))
ax = chart.gca()
ax.scatter(transformed_data['x_data'], transformed_data['adjusted_y'], alpha=0.7)
ax.set_title("Data Relationship with Interactive Influence")
ax.set_xlabel("X Variable")
ax.set_ylabel("Adjusted Y Variable")
chart

# Dynamic Markdown Output
mo.md(
    f"--- \n"
    f"**Analysis Note:** The interactive visualization shows that when the influence factor is **{influence_slider.value:.1f}**, the base Y relationship is scaled accordingly. "
    f"This allows for an immediate assessment of how changes in the slope affect the visual distribution and magnitude of the data."
)
