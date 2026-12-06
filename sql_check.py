import pandas as pd,sqlite3
con = sqlite3.connect("data/linehaul.db")
# 昨天库里只有 raw 表（21960 行原始数据）。
# 今天把清洗后的数据导成第二张表，才能跟昨天 pandas 算的 0.804 对上。
pd.read_csv("data/clean/linehaul_clean.csv").to_sql(
    "trips_clean", con, index=False, if_exists="replace"
)
# 1) 全局平均装载率 —— 对应昨天 pandas 的 d["load_ratio"].mean()
q1 = """
SELECT
    COUNT(*) AS n,
    ROUND(AVG(1.0 * load_ton / capacity_ton), 3) AS avg_load_ratio,
    ROUND(1.0 * SUM(load_ton) / SUM(capacity_ton), 3) AS fleet_load_ratio
FROM trips_clean
"""
print("全局:", con.execute(q1).fetchone())
# 2) 装载率最低 5 条线路 —— 对应昨天 pandas 的 groupby().sort_values().head()
q2 = """
SELECT line_id, ROUND(AVG(1.0 * load_ton / capacity_ton), 3) AS load_ratio
FROM trips_clean
GROUP BY line_id
ORDER BY load_ratio ASC
LIMIT 5
"""
print("最低5条:")
for row in con.execute(q2):
    print(" ", row)