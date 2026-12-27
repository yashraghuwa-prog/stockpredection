import pandas as pd

toy = pd.DataFrame(
    {"Close": [100, None, 105], "Volume": [500, 700, None]},
    index=["Mon", "Tue", "Wed"],
)

print(toy.head(2))