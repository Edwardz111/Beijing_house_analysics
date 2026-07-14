import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats

df = pd.read_csv('huairou.csv')

df['面积(㎡)'] = pd.to_numeric(df['面积(㎡)'], errors='coerce')
df['总价(万)'] = pd.to_numeric(df['总价(万)'], errors='coerce')
df_clean = df.dropna(subset=['面积(㎡)', '总价(万)'])
df_clean = df_clean[(df_clean['面积(㎡)'] > 0) & (df_clean['总价(万)'] > 0)]

#相关系数
correlation = df_clean['面积(㎡)'].corr(df_clean['总价(万)'])
r_squared = correlation**2

plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(figsize=(14, 10))

scatter = ax.scatter(
    df_clean['面积(㎡)'], 
    df_clean['总价(万)'],
    alpha=0.7,
    s=80,
    c=df_clean['总价(万)'],
    cmap='viridis',
    edgecolors='black',
    linewidth=0.3
)

slope, intercept, r_value, p_value, std_err = stats.linregress(df_clean['面积(㎡)'], df_clean['总价(万)'])
line_x = np.linspace(df_clean['面积(㎡)'].min(), df_clean['面积(㎡)'].max(), 100)
line_y = slope * line_x + intercept
ax.plot(line_x, line_y, color='red', linewidth=2.5, label=f'Trend Line (R方={r_squared:.3f})')

ax.set_xlabel('房屋面积 (平方米)', fontsize=13, weight='bold')
ax.set_ylabel('总价 (万元)', fontsize=13, weight='bold')
ax.set_title('二手房面积与总价关系散点图', fontsize=16, weight='bold', pad=20)

ax.grid(True, linestyle='--', alpha=0.6, linewidth=0.5)

cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('总价 (万元)', fontsize=12, weight='bold')

# 添加相关性信息文本
info_text = f'数据点数: {len(df_clean):,} 套\n相关系数: {correlation:.4f}\n决定系数 R方: {r_squared:.4f}'
ax.text(0.05, 0.95, info_text, transform=ax.transAxes, fontsize=12,
        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.8))

ax.legend(loc='upper right', fontsize=11)
plt.tight_layout()
plt.show()
