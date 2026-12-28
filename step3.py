import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://localhost/stocks")
df = pd.read_sql('SELECT "Date", "Close" FROM prices ORDER BY "Date"', engine)

prices = df[["Close"]].values
split = int(len(prices) * 0.8)

# TODO 1: fit a MinMaxScaler on the first 80% only

scaler=MinMaxScaler()
scaler.fit(prices[:split])

# TODO 2: transform ALL prices with it
scaled_prices=scaler.transform(prices)

def make_sequences(values, window):
    X, Y = [], []
    for i in range(window, len(values)):
       
     # TODO 3: append the past `window` values to X, and values[i] to y
       X.append(values[i-window:i])
       Y.append(values[i])

    return np.array(X), np.array(Y)

# TODO 4: build training data with window=60 and print both shapes
X_train,Y_train=make_sequences(
    scaled_prices[:split],60
)

print(X_train.shape)
print(Y_train.shape)