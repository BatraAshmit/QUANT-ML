#regime detection 

hidden_states = hmm.predict(X)

hmm_df["state"] = hidden_states
hmm_df.head()

state_summary = hmm_df.groupby('state')[['spot_ret', 'volatility']].mean()
state_summary

state_order = state_summary["spot_ret"].sort_values()

down_state = state_order.index[0]
side_state = state_order.index[1]
up_state   = state_order.index[2]

def map_regime(state):
    if state == up_state:
        return 1      # Uptrend
    elif state == down_state:
        return -1     # Downtrend
    else:
        return 0      # Sideways

hmm_df["regime"] = hmm_df["state"].apply(map_regime)
hmm_df.head()

df = df.iloc[-len(hmm_df):].copy()
df["regime"] = hmm_df["regime"].values

df[["date", "spot_close", "ema_signal", "regime"]].head()

df["regime"].value_counts()
df["ema_signal"].value_counts()

