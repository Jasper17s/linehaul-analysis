import pandas as pd
import numpy as np
rng = np.random.default_rng(42)
rows = []
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
lines = [f"L{i:02d}" for i in range(1, 21)]
for d in dates:
    for line in lines:
        for trip in range(1, 4):
            capacity = float(rng.choice([18, 25, 32]))
 # 核载吨位
            distance = float(rng.integers(80, 400))
# 里程 km
 # 月台占用跟线路挂钩：L01 低、L20 高
            base_dock = 0.35 + 0.50 * (int(line[1:]) - 1) / 19
            dock = float(np.clip(rng.normal(base_dock, 0.08), 0.15, 0.98))
            load_ratio = float(np.clip(
                rng.normal(0.82 - 0.15 * (dock - 0.5), 0.08), 0.45, 0.98))
            load = round(capacity * load_ratio, 2)
            planned = d + pd.Timedelta(hours=8 + trip * 4)
            delay = int(dock * 60 * rng.uniform(0.3, 1.0))
            actual = planned + pd.Timedelta(minutes=delay)
            arrive = actual + pd.Timedelta(hours=distance / 60)
            driver_hours = round(float(rng.uniform(4, 9)), 1)
            cutoff = planned - pd.Timedelta(hours=2)
            fuel = round(distance * 0.35 * rng.uniform(0.9, 1.1), 2)
            rows.append([
                d.date(), line, trip, f"车型{int(capacity)}吨", capacity, load,
                distance, planned, actual, arrive, round(dock, 2),
                driver_hours, cutoff, fuel,
            ])
cols = ["date", "line_id", "trip_id", "vehicle_type", "capacity_ton",
                    "load_ton", "distance_km", "planned_depart", "actual_depart",
                    "arrive_time", "dock_occupancy", "driver_hours", "cutoff_time",
                    "fuel_cost_yuan"]
df = pd.DataFrame(rows, columns=cols)
df.to_csv("data/raw/linehaul_raw.csv", index=False, encoding="utf-8-sig")
print("行数:", df.shape[0])
print(df.head())