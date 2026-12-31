
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sqlalchemy import create_engine
from tensorflow import keras

engine = create_engine("postgresql+psycopg2://localhost/stocks")
model = keras.models.load_model("lstm.keras")

def forecast_next_close() -> dict:
    """Experimental forecast of Reliance's next closing price."""

    df = pd.read_sql(
        'SELECT "Close" FROM prices ORDER BY "Date" ASC',
        engine
    )


    prices = df[["Close"]].values
    
    ## check line is used here as if

    if len(prices) < 60:
        return {"error": "Not enough historical data"}

    scaler = MinMaxScaler().fit(prices[:int(len(prices) * 0.8)])

    scaled_prices = scaler.transform(prices)
    last_60 = scaled_prices[-60:]

    X = last_60.reshape(1, 60, 1)

    pred = scaler.inverse_transform(
        model.predict(X, verbose=0)
    )

    return {
        "forecast": float(pred[0][0]),
        "latest_close": float(prices[-1][0]),
        "Warning": "Experimental. Not investment advice."
    }
