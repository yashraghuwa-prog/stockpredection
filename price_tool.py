import pandas as pd 
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://localhost/stocks")

def get_price_summary(days:int)->dict:
    """ Reliance share price changes over the last N  trading days."""
    query ='SELECT "Date","Close" From [prices order by "Dare" desc Limit %(n)s'
    df = pd.read_sql(query, engine, params={"n": days})
    latest = float(df["Close"].iloc[0])
    oldest = float(df["Close"].iloc[-1])      # TODO 1: the last row's Close
    change = ((latest-oldest)/oldest)  *100      # TODO 2: percentage change from oldest to latest
    return {
        "latest_date": str(df["Date"].iloc[0]),
        "latest_close": latest, "change_percent": change
     }

