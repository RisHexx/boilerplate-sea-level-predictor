import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    df = pd.read_csv('epa-sea-level.csv')
    fig, ax = plt.subplots()
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])
    fit = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years = pd.Series(range(1880, 2051))
    ax.plot(years, fit.intercept + fit.slope * years)
    recent = df[df['Year'] >= 2000]
    recent_fit = linregress(recent['Year'], recent['CSIRO Adjusted Sea Level'])
    recent_years = pd.Series(range(2000, 2051))
    ax.plot(recent_years, recent_fit.intercept + recent_fit.slope * recent_years)
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    fig.savefig('sea_level_plot.png')
    return ax
