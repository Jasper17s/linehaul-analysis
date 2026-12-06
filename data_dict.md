# 数据字典
| 字段 | 中文 | 类型 | 说明 |
| ---- | ---- | ---- | ---- |
| date | 日期 | date | 2024 全年（闰年 366 天） |
| line_id | 线路编号 | str | L01-L20，20 条干支线 |
| trip_id | 班次号 | int | 每条线每天 3 趟 |
| vehicle_type | 车型 | str | 核载吨位不同 |
| capacity_ton | 核载吨位 | float | 装得下的上限 |
| load_ton | 实际货量 | float | 装了多少 |
| distance_km | 里程 | float | 该线路公里数 |
| planned_depart | 计划发车 | datetime | 原定几点走 |
| actual_depart | 实际发车 | datetime | 实际几点走 |
| arrive_time | 到达时刻 | datetime | 到目的场时间 |
| dock_occupancy | 月台占用率 | float | 0–1，越高分拣越慢 |
| driver_hours | 司机连续工时 | float | 硬约束，超过要换班 |
| cutoff_time | 截单时刻 | datetime | 计划发车前 2h |
| fuel_cost_yuan | 干线燃油成本 | float | 算单吨公里成本用 |
****车型\计划发车 \实际发车\实际货量 
- 今天做了：14 个字段各写了一句自己的话，标出 2 处疑问（车型该按厢长还是吨位、ascending 降序取到的是最大值），两个数能脱稿复述（366×20×3=21960，清洗剔除 200、补齐 100 后得 21760），用 SQL 复算装载率跟 pandas 对上了。
- 数据库**真实执行顺序不一样**：
`FROM → WHERE → GROUP BY → 聚合计算 → SELECT → ORDER BY → LIMIT`
- `for row in con.execute(q2):` → 变量名叫 row，后面 print (row)，要用这行数据
`for _ in con.execute(q2):` → 变量名叫 `_`，约定：这个值我不用，只是跑一遍循环
`for in con.execute(q2):` → 错误！in 前面必须放变量，不能空白
- q1、q2之所以是三引号字符串，是存一段代码进去，后面可以直接调用
- 卡住的地方：db 里原本只有 raw 表（21960 行原始），直接算装载率跟清洗后的 0.804 对不上；把清洗后的 CSV 导成 trips_clean 表才对上。
- 12/6 完成：3 指标出数（装载率 0.804 / 单吨公里成本 0.019 / 异常率 0.230）+ SQL 双验对上 pandas + 英文 README 成品；待推 GitHub