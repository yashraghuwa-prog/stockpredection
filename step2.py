import pandas as pd
from sqlalchemy import create_engine
import os


engine = create_engine(os.getenv("DATABASE_URL", "postgresql+psycopg2://localhost/stocks"))
df= pd.read_csv("reliance.csv",parse_dates=["Date"])
df.to_sql(
    name="prices",
    con=engine,
    if_exists="replace",
    index=False,
    )

query="""
Select "Date","Return"
from prices
order by "Return" desc
limit 5
"""
print(pd.read_sql(query,engine))

yearly_query="""
Select 
   extract(year from"Date") as year,
   avg("Return") as avg_return
   from prices
   group by extract(year from "Date")
   Having avg("Return")>0
   Order By year;
"""

print(pd.read_sql(yearly_query,engine))
