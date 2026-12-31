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

from tensorflow import keras

X_test,Y_test=make_sequences(scaled_prices[split-60:], 60)
model = keras.Sequential([
    keras.layers.Input(shape=(60, 1)),
    keras.layers.LSTM(50),
    keras.layers.Dense(1)
])
model.compile(optimizer="adam",loss="mse")
model.fit(X_train,Y_train,epochs=20,batch_size=32)

model.save("lstm.keras")


import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error

pred_scaled = model.predict(X_test)

# Convert scaled predictions back to actual stock prices
pred = scaler.inverse_transform(pred_scaled)

# Actual closing prices
actual = prices[split:]

# Naive prediction: previous day's closing price
naive = prices[split-1:-1]

print("LSTM:", np.sqrt(mean_squared_error(actual, pred)))
print("Naive:", np.sqrt(mean_squared_error(actual, naive)))

plt.figure(figsize=(12, 6))
plt.plot(actual, label="Actual")
plt.plot(pred, label="LSTM Predicted")
plt.legend()
plt.title("Reliance Stock Price Prediction")
plt.xlabel("Days")
plt.ylabel("Closing Price (₹)")
plt.show()