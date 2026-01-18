

import pandas as pd

# Convert datetime
df_spot["date"] = pd.to_datetime(df_spot["date"])
df_fut["date"]  = pd.to_datetime(df_fut["date"])

# Sort
df_spot = df_spot.sort_values("date")
df_fut  = df_fut.sort_values("date")

# Rename columns to avoid clashes
df_spot = df_spot.rename(columns={
    "open": "spot_open",
    "high": "spot_high",
    "low": "spot_low",
    "close": "spot_close",
    "volume": "spot_volume"
})

df_fut = df_fut.rename(columns={
    "open": "fut_open",
    "high": "fut_high",
    "low": "fut_low",
    "close": "fut_close",
    "volume": "fut_volume",
    "oi": "fut_oi"
})

# Merge on timestamp
df = pd.merge(df_spot, df_fut, on="date", how="inner")

df.head(), df.shape
