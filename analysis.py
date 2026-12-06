import pandas as pd
import numpy as np
import sqlite3
d=pd.read_csv('data/clean/linehaul_clean.csv')
print('数据',d.shape)
print('列',list(d.columns))
# 指标1：装载率 = 货量 / 核载
d['装载率']=1.0*d['load_ton']/d['capacity_ton']
print('全局装载率:',round(d['装载率'].mean(),3))
# 按线路汇总，取最低5条（升序）
d1=d.groupby('line_id')['装载率'].mean().sort_values(ascending=True).head(5)
print('装载率最低的五条线路：',d1)
d['cost_per_ton']=1.0*d['fuel_cost_yuan']/(d['load_ton']*d['distance_km'])
print('全局单位公里成本:',round(d['cost_per_ton'].mean(),3))
d2=d.groupby('line_id')['cost_per_ton'].mean().sort_values(ascending=False).head(5)
print('单吨公里成本最高的五条线路:',d2)
# 判断两批线路是不是同一批（不看顺序）
s1 = d1.index
s2 = d2.index
print('装载率最低的5条:', set(s1))
print('成本最高的5条:', set(s2))
print('是同一批线路吗:', set(s1) == set(s2))

# 连顺序都一样吗（更严格）
print('顺序也完全一致吗:', list(d1.index) ==list(d2.index))
print(d.groupby('line_id')['capacity_ton'].mean().loc[['L18','L19']])
#指标3：线路异常识别
d['actual_depart']=pd.to_datetime(d['actual_depart'])
d['planned_depart']=pd.to_datetime(d['planned_depart'])
d['晚点分钟']=(d['actual_depart']-d['planned_depart']).dt.total_seconds()/60
mask=(d['装载率']<0.6)|(d['晚点分钟']>30)
abnormal=d[mask]
print('异常线路比例:',round(len(abnormal)/len(d),3))
print('异常线路最多的五条线路',abnormal.groupby('line_id').size().sort_values(ascending=False).head(5))
print('线路异常概率最高的五条线路',(round(abnormal.groupby('line_id').size()/d.groupby('line_id').size(),3)).sort_values(ascending=False).head(5))
