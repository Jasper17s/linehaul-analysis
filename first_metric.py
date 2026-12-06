import pandas as pd
d=pd.read_csv('data/clean/linehaul_clean.csv')
d['load_ratio']=d['load_ton']/d['capacity_ton']
print('全局平均装载率:',round(d['load_ratio'].mean(),3))
print(d.groupby('line_id')['load_ratio'].mean().sort_values(ascending=True).head())
