from numpy import mean
import pandas as pd
from yfinance import Market
Interest_rate_data = pd.read_csv('Interest Rate Data.csv')
Market_data = pd.read_csv('S&P Daily.csv')
Currency_data = pd.read_csv('Dollar Index Data.csv')

high_rate_dates = Interest_rate_data.loc[Interest_rate_data['Percentage Change'] > 0.08, "Date"]
market_filtered = Market_data[Market_data["Date"].isin(high_rate_dates)]
Currency_filtered = Currency_data[Currency_data["Date"].isin(high_rate_dates)]

print("S&P AVG change for positive shocks",mean(market_filtered['Percentage Change']))
print("Dollar Index AVG change for positive shocks",mean(Currency_filtered['Percentage Change']))


low_rate_dates = Interest_rate_data.loc[Interest_rate_data['Percentage Change'] < -0.08, "Date"]
market_filtered2 = Market_data[Market_data["Date"].isin(low_rate_dates)]
Currency_filtered2 = Currency_data[Currency_data["Date"].isin(low_rate_dates)]

print("S&P AVG change for negative shocks",mean(market_filtered2['Percentage Change']))
print("Dollar Index AVG change for negative shocks",mean(Currency_filtered2['Percentage Change']))
#print(Interest_rate_data.corrwith(Market_data, axis = 1))
"""
Interest_rate_data['Date'] = pd.to_datetime(Interest_rate_data['Date'])
Market_data['Date'] = pd.to_datetime(Market_data['Date'])
merged = pd.merge(
    Interest_rate_data[['Date', 'Value']],
    Market_data[['Date', 'Value']],
    on='Date',
    how='inner',
    suffixes=('_ir', '_md')
    )
market_interest_cor = merged['Value_ir'].corr(merged['Value_md'])
print(market_interest_cor)
Interest_rate_data['Date'] = pd.to_datetime(Interest_rate_data['Date'])
Currency_data['Date'] = pd.to_datetime(Currency_data['Date'])
merged = pd.merge(
    Interest_rate_data[['Date', 'Value']],
    Currency_data[['Date', 'Value']],
    on='Date',
    how='inner',
    suffixes=('_ir', '_md')
    )
currency_interest_cor = merged['Value_ir'].corr(merged['Value_md'])
print(currency_interest_cor)
"""