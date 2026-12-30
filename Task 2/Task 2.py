import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf
#import data
df = pd.read_csv('sp500.csv')
#drop first two rows (containing string values)
df.drop(df.head(2).index, inplace=True)
#get weekly return data
df['Date'] = pd.to_datetime(df['Price'])
df['Week'] = df['Date'].dt.to_period('W').apply(lambda r: r.start_time)
weekly = df.drop_duplicates(subset=['Week'], keep='first', ignore_index=False)
weekly["Close"] = weekly["Close"].apply(pd.to_numeric, errors='ignore')
weekly["Returns"] = (weekly["Close"].pct_change().dropna())*100
#plot weekly returns
plt.figure(figsize=(12,6))
plt.plot(weekly['Week'], weekly['Returns'], label='Weekly Returns (%)', color='blue')
plt.title('S&P 500 Weekly Returns Over Time')
plt.xlabel('Date')
plt.ylabel('Weekly Returns (%)')
plt.axhline(0, color='red', linestyle='--', linewidth=1)
plt.legend()
plt.grid()
plt.show()
