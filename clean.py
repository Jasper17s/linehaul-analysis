import pandas as pd
df = pd.read_csv("data/raw/linehaul_dirty.csv")
print("清洗前行数:", len(df))
# 清洗1：空值处理 —— 到达时间缺失的，用"计划到达"逻辑补：发车+里程/60小时
df["arrive_time"] = pd.to_datetime(df["arrive_time"], errors="coerce")
mask = df["arrive_time"].isna()
df.loc[mask, "arrive_time"] = (
    pd.to_datetime(df.loc[mask, "actual_depart"])
    + pd.to_timedelta(df.loc[mask, "distance_km"] / 60, unit="h"))
print("补齐到达时间:", int(mask.sum()))
# 清洗2：装载率越界 —— load_ton > capacity_ton 或 <=0，标记为异常并剔除
df["load_ratio"] = df["load_ton"] / df["capacity_ton"]
bad = (df["load_ratio"] > 1) | (df["load_ratio"] <= 0)
print("装载率异常剔除:", int(bad.sum()))
df = df[~bad].copy()
# 清洗3：去掉完全重复行
before = len(df)
df = df.drop_duplicates()
print("重复行剔除:", before - len(df))
df.to_csv("data/clean/linehaul_clean.csv", index=False, encoding="utf-8-sig")
print("清洗后行数:", len(df))
