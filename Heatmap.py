import folium
from folium.plugins import HeatMap
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#数据准备
district_data = {
    'district': ['东城区', '海淀区', '怀柔区', '通州区'],
    'lat': [39.9289, 39.9590, 40.3179, 39.9086],
    'lon': [116.4206, 116.2982, 116.6344, 116.6562],
    'price_per_sqm': [102534, 79749, 23826, 33471], 
    'total_value': [2562.49, 1821.94, 559.93, 787.05] 
}

df = pd.DataFrame(district_data)

#单位面积价格热力图
plt.figure(figsize=(12, 10))

#创建北京地图
m1 = folium.Map(location=[39.95, 116.38], zoom_start=10, tiles='CartoDB dark_matter')

heat_data_price = [[row['lat'], row['lon'], row['price_per_sqm']] for _, row in df.iterrows()]
HeatMap(
    heat_data_price, 
    min_opacity=0.3,
    radius=50, 
    blur=45, 
    max_zoom=13,
    gradient={0.3: 'blue', 0.5: 'lime', 0.7: 'orange', 1: 'red'}
).add_to(m1)


for _, row in df.iterrows():
    folium.CircleMarker(
        location=[row['lat'], row['lon']],
        radius=8,
        popup=f"{row['district']}<br>单价：{row['price_per_sqm']:,}元/㎡",
        color='white',
        fill_color='red',
        fill_opacity=0.8
    ).add_to(m1)

m1.save('price_per_sqm_heatmap.html')


#总金额热力图
m2 = folium.Map(location=[39.95, 116.38], zoom_start=10, tiles='CartoDB dark_matter')
heat_data_total = [[row['lat'], row['lon'], row['total_value']] for _, row in df.iterrows()]
HeatMap(
    heat_data_total, 
    min_opacity=0.3,
    radius=50, 
    blur=45, 
    max_zoom=13,
    gradient={0.3: 'lightblue', 0.5: 'yellow', 0.7: 'pink', 1: 'purple'}
).add_to(m2)

#添加区域标记
for _, row in df.iterrows():
    folium.CircleMarker(
        location=[row['lat'], row['lon']],
        radius=8,
        popup=f"{row['district']}<br>总金额：{row['total_value']}亿元",
        color='white',
        fill_color='purple',
        fill_opacity=0.8
    ).add_to(m2)
m2.save('total_value_heatmap.html')
