import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('huairou.csv')
df['面积(㎡)'] = pd.to_numeric(df['面积(㎡)'], errors='coerce')
df = df.dropna(subset=['面积(㎡)'])

#定义面积区间划分标准
bins = [0, 90, 144, 300, 500, float('inf')]
labels = ['90㎡以下\n(小户型)', '90-144㎡\n(普通住宅)', '144-300㎡\n(大平层)', '300-500㎡\n(别墅)', '500㎡以上\n(豪华别墅)']


df['面积区间'] = pd.cut(df['面积(㎡)'], bins=bins, labels=labels, right=False)

area_counts = df['面积区间'].value_counts().sort_index()
area_percentages = (area_counts / len(df) * 100).round(2)
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

wedges, texts, autotexts = ax1.pie(
    area_counts,
    labels=labels,
    autopct=lambda pct: f'{pct:.2f}%\n({int(pct/100.*sum(area_counts))}套)',
    startangle=90,
    colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'],
    textprops={'fontsize': 11, 'weight': 'bold'},
    explode=(0.05, 0, 0, 0.05, 0.1)
)

ax1.set_title('房源面积分布饼图', fontsize=16, weight='bold', pad=20)

ax1.legend(wedges, labels,
           title="面积区间",
           loc="center left",
           bbox_to_anchor=(-0.3, 0, 0.3, 1))

total_houses = len(df)
fig.suptitle(f'二手房面积分布分析  总房源数: {total_houses:,} 套\n\n', 
             fontsize=18, weight='bold', y=0.98)
plt.tight_layout()
plt.show()