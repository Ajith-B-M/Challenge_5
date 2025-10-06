import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    data = pd.read_csv("epa-sea-level.csv")
    

    data['CSIRO Adjusted Sea Level'] = pd.to_numeric(data['CSIRO Adjusted Sea Level'], errors='coerce')
    data['Year'] = pd.to_numeric(data['Year'], errors='coerce')
    

    data = data.dropna(subset=['Year', 'CSIRO Adjusted Sea Level'])
    
    plt.figure(figsize=(10,6))
    plt.scatter(data['Year'], data['CSIRO Adjusted Sea Level'], color='blue', label='Data points')
    
    slope_all, intercept_all, _, _, _ = linregress(data['Year'], data['CSIRO Adjusted Sea Level'])
    years_extended = list(range(int(data['Year'].min()), 2051))
    line_all = [(slope_all * year + intercept_all) for year in years_extended]
    plt.plot(years_extended, line_all, 'r', label='Fit: All Data')
    
    data_recent = data[data['Year'] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(data_recent['Year'], data_recent['CSIRO Adjusted Sea Level'])
    line_recent = [(slope_recent * year + intercept_recent) for year in years_extended]
    plt.plot(years_extended, line_recent, 'g', label='Fit: 2000 onwards')
    
   
    sea_level_2050_all = slope_all * 2050 + intercept_all
    sea_level_2050_recent = slope_recent * 2050 + intercept_recent
    print(f"Predicted sea level in 2050 (all data): {sea_level_2050_all:.2f} inches")
    print(f"Predicted sea level in 2050 (2000 onwards): {sea_level_2050_recent:.2f} inches")
    

    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    plt.legend()
    
    plt.savefig("sea_level_plot.png")
    plt.show()

draw_plot()