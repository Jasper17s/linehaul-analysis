import pandas as pd,sqlite3
con = sqlite3.connect("data/linehaul.db")
pd.read_csv("data/raw/linehaul_raw.csv").to_sql("trips", con, index=False, if_exists="replace")
