# Python Financial Markets and Economic Data Analysis

A collection of Python scripts and Jupyter notebooks exploring financial-market behaviour, macroeconomic indicators and time-series data.

## Project themes

### Financial markets and macroeconomic shocks
The scripts compare changes in interest-rate data with movements in the S&P 500 and the US Dollar Index, including average market movements on dates with larger positive or negative rate changes.

### Equity-market returns
A script processes S&P 500 price data into weekly observations, calculates percentage returns and plots the return series over time.

### Commodities and international trade
A notebook compares annual changes in copper prices with measures of China's exports, imports, trade balance and trade-to-GDP ratio.

### Bitcoin return dynamics
A notebook examines the relationship between daily Bitcoin returns and a lagged return series using a simple OLS regression. A separate notebook estimates an ARCH(1) volatility model with a Student-t error distribution.

## Technology

- Python
- pandas and NumPy
- Matplotlib
- Statsmodels
- ARCH
- yfinance (imported by some scripts)

## Repository contents

The repository contains the original analysis scripts, notebooks and supporting CSV datasets. File names such as `Task_1.py`, `Task 3.ipynb`, `Task 4.ipynb` and `Task 6.ipynb` reflect the original working sequence.

## Running the analyses

1. Clone the repository.
2. Use a Python environment with the packages imported by the relevant script or notebook.
3. Run the script or open the notebook from the repository root so its relative CSV file paths resolve.

There is currently no pinned `requirements.txt`. Dependencies vary by analysis; common packages include:

```bash
pip install pandas numpy matplotlib statsmodels yfinance arch
```

## Scope and limitations

These are exploratory analyses and educational projects. The notebooks do not establish causal relationships or demonstrate a deployable investment strategy. Results depend on the supplied datasets, date alignment and modelling assumptions.
