import pandas as pd
from sqlalchemy import create_engine

engine=create_engine("postgresql+psycopg2://localhost/stocks")
df= pd.read_csv("reliance.csv")
df.to_sql(
    name="prices",
    con=engine,
    if_exists="replace",
    index=False,
    )

