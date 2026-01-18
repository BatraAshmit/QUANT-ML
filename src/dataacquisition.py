#USED KITE CONNECT FOR DATA ACQUISITION


#importing the dataframe 
import pandas as pd

instruments_nse = pd.DataFrame(kite.instruments("NSE"))
instruments_nfo = pd.DataFrame(kite.instruments("NFO"))

print(instruments_nse.shape, instruments_nfo.shape)


#SPOT_TOKEN
nifty_spot_row = instruments_nse[
    instruments_nse["tradingsymbol"] == "NIFTY 50"
].iloc[0]

SPOT_TOKEN = nifty_spot_row["instrument_token"]
print("SPOT TOKEN:", SPOT_TOKEN)

#FUTURE_TOKEN
import datetime as dt

today = dt.date.today()

nifty_fut = instruments_nfo[
    (instruments_nfo["name"] == "NIFTY") &
    (instruments_nfo["instrument_type"] == "FUT") &
    (instruments_nfo["expiry"] >= today)
].sort_values("expiry").iloc[0]

FUT_TOKEN = nifty_fut["instrument_token"]
print("FUT TOKEN:", FUT_TOKEN)

#SELECTING THE TIMEFRAME
from datetime import datetime

START_DATE=datetime(2025, 11, 1)
END_DATE=datetime(2025, 12, 31)


#SPOT DATA
spot_data = kite.historical_data(
    instrument_token=SPOT_TOKEN,
    from_date=START_DATE,
    to_date=END_DATE,
    interval="5minute"
)

df_spot = pd.DataFrame(spot_data)
df_spot.to_csv("nifty_spot_5min.csv", index=False)

df_spot.head()


#FUTURE_DATA
fut_data = kite.historical_data(
    instrument_token=FUT_TOKEN,
    from_date=START_DATE,
    to_date=END_DATE,
    interval="5minute",
    oi=True
)

df_fut = pd.DataFrame(fut_data)
df_fut.to_csv("nifty_futures_5min.csv", index=False)

df_fut.head()
