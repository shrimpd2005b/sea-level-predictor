import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")
    
    # Ensure columns are numeric
    df["Year"] = pd.to_numeric(df["Year"], errors='coerce')
    df["CSIRO Adjusted Sea Level"] = pd.to_numeric(df["CSIRO Adjusted Sea Level"], errors='coerce')
    
    # Use only rows with CSIRO data for scatter and regressions
    df_clean = df.dropna(subset=["CSIRO Adjusted Sea Level"])
    
    # Create scatter plot (only where data exists)
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(df_clean["Year"], df_clean["CSIRO Adjusted Sea Level"], label="Data points")
    
    # Line of best fit using ALL available CSIRO data
    res_all = linregress(df_clean["Year"], df_clean["CSIRO Adjusted Sea Level"])
    x_all = list(range(1880, 2051))  # Extend to 2050
    y_all = [res_all.intercept + res_all.slope * year for year in x_all]
    ax.plot(x_all, y_all, color="red", label="Fit: All data")
    
    # Line of best fit using data from YEAR >= 2000
    df_recent = df_clean[df_clean["Year"] >= 2000]
    res_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    x_recent = list(range(2000, 2051))  # Extend to 2050
    y_recent = [res_recent.intercept + res_recent.slope * year for year in x_recent]
    ax.plot(x_recent, y_recent, color="green", label="Fit: 2000 onwards")
    
    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")
    ax.legend()
    
    # Optional: set x-axis limits to show the extension clearly
    ax.set_xlim(1880, 2050)
    
    # Save and return
    fig.savefig("sea_level_plot.png")
    return fig

plt.show()