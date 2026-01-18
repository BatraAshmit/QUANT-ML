#strategy 

import numpy as np

df["position"] = 0

df.loc[
    (df["ema_signal"] == 1) & (df["regime"] == 1),
    "position"
] = 1

df.loc[
    (df["ema_signal"] == -1) & (df["regime"] == -1),
    "position"
] = -1

df["position"] = df["position"].shift(1)
df = df.dropna().reset_index(drop=True)

df["strategy_return"] = df["position"] * df["spot_ret"]

df["cum_strategy_return"] = (1 + df["strategy_return"]).cumprod()
horizon = 5  # try 3 or 5

df["future_return"] = (
    df["strategy_return"]
    .rolling(horizon)
    .sum()
    .shift(-horizon)
)

threshold = df["future_return"].abs().quantile(0.6)

df["profitable"] = (
    df["future_return"] > threshold
).astype(int)

df = df.dropna().reset_index(drop=True)


df[["strategy_return", "profitable"]].head(10)


df[["date", "ema_signal", "regime", "position", "strategy_return"]].head(10)

trade_df = df[df["position"] != 0].copy()
trade_df.reset_index(drop=True, inplace=True)

trade_df["target_return"] = trade_df["strategy_return"].shift(-1)
trade_df = trade_df.dropna().reset_index(drop=True)
trade_df["profitable"] = (trade_df["target_return"] > 0).astype(int)

trade_df[["position", "target_return", "profitable"]].head(10)
trade_df["profitable"].value_counts()

df["strategy_return"].describe()
df["strategy_return"].describe()

df["position"].value_counts()

features = [
    "ema_dist",
    "ema_5_slope",
    "ema_15_slope",
    "volatility",
    "regime",
    "position"
]

trade_mask = df["position"] != 0

X = df.loc[trade_mask, features]
y = df.loc[trade_mask, "profitable"]

