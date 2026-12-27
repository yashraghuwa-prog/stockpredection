import pandas as pd
import yfinance as yf

df= yf.download("RELIANCE.NS",period ="10y",auto_adjust=True)
df.columns=df.columns.get_level_values(0)

df.dropna(inplace=True)

df["Return"]=df["Close"].pct_change()

print(df.head())

df.dropna(inplace=True)

print(df.shape)
print(df.isnull().sum())

df.to_csv("reliance.csv",index=True)




