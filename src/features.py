df["ema_5"]  = df["spot_close"].ewm(span=5, adjust=False).mean()
df["ema_15"] = df["spot_close"].ewm(span=15, adjust=False).mean()

# EMA crossover signal
df["ema_signal"] = np.where(df["ema_5"] > df["ema_15"], 1, -1)
# NEW FEATURE 1: EMA distance
df["ema_dist"] = (df["ema_5"] - df["ema_15"]) / df["spot_close"]

# NEW FEATURE 2: Volatility
df["volatility"] = df["spot_ret"].rolling(20).std()

# NEW FEATURE 3: EMA slopes
df["ema_5_slope"] = df["ema_5"].diff()
df["ema_15_slope"] = df["ema_15"].diff()

#Save data
df.to_csv("nifty_master_5min.csv", index=False)
print("Saved: nifty_master_5min.csv")

import numpy as np

# Rolling volatility (how wild price is moving)
df["volatility"] = df["spot_ret"].rolling(window=20).std()

# Drop NaNs created by rolling
hmm_df = df[["spot_ret", "volatility"]].dropna().reset_index(drop=True)

hmm_df.head()





