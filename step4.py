import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import StandardScaler  # CHANGED
from sqlalchemy import create_engine
from tensorflow import keras

engine = create_engine("postgresql+psycopg2://localhost/stocks")
df = pd.read_sql('SELECT "Date", "Return" FROM prices ORDER BY "Date"', engine)  # CHANGED

returns = df[["Return"]].values  # CHANGED
split = int(len(returns) * 0.8)

scaler = StandardScaler()  # CHANGED
scaler.fit(returns[:split])  # training data only
scaled = scaler.transform(returns)


def make_sequences(values, window):
    X, Y = [], []
    for i in range(window, len(values)):
        X.append(values[i - window:i])
        Y.append(values[i])
    return np.array(X), np.array(Y)


X_train, Y_train = make_sequences(scaled[:split], 60)
X_test, _ = make_sequences(scaled[split - 60:], 60)

model = keras.Sequential([
    keras.layers.Input(shape=(60, 1)),
    keras.layers.LSTM(50),
    keras.layers.Dense(1),
])
model.compile(optimizer="adam", loss="mse")
model.fit(X_train, Y_train, epochs=20, batch_size=32)

pred = scaler.inverse_transform(model.predict(X_test))
actual = returns[split:]
naive = np.zeros_like(actual)  # CHANGED: "the price won't change"

print("LSTM:", np.sqrt(mean_squared_error(actual, pred)))
print("Naive:", np.sqrt(mean_squared_error(actual, naive)))

plt.figure(figsize=(12, 6))
plt.plot(actual, label="Actual")
plt.plot(pred, label="LSTM Predicted")
plt.legend()
plt.title("Reliance Daily Return Prediction")  # CHANGED
plt.xlabel("Days")
plt.ylabel("Daily return")  # CHANGED
plt.show()