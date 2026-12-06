import pandas as pd
import numpy as np
rng = np.random.default_rng(7)
df = pd.read_csv("data/raw/linehaul_raw.csv")
idx = rng.choice(df.index, size=300, replace=False)
df.loc[idx[:100], "load_ton"] = 0                 # 100 条空载录入错
df.loc[idx[100:200], "load_ton"] = 999            # 100 条货量超核载
df.loc[idx[200:], "arrive_time"] = ""             # 100 条到达时间缺失
df.to_csv("data/raw/linehaul_dirty.csv", index=False, encoding="utf-8-sig")
print("脏数据已生成:", df.shape[0])