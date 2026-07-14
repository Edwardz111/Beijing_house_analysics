import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('haidian.csv')
df['单价(元/㎡)'] = pd.to_numeric(df['单价(元/㎡)'], errors='coerce')
df = df.dropna(subset=['单价(元/㎡)'])

#计算
total_price = df['单价(元/㎡)']
max_price = total_price.max()
min_price = total_price.min()
mean_price = total_price.mean()
median_price = total_price.median()
q1 = total_price.quantile(0.25)
q3 = total_price.quantile(0.75)

plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False


plt.figure(figsize=(12, 8))
box_plot = sns.boxplot(y=total_price, color="#2D38B8", width=0.5)
plt.axhline(y=mean_price, color='red', linestyle='--', linewidth=2, label=f'均值: {mean_price:.2f}')

# 标注关键统计值
offset = total_price.std() * 0.1
plt.text(0.1, max_price + offset, f'max: {max_price:.2f}', 
         fontsize=12, color='darkred', weight='bold')
plt.text(0.1, min_price - offset*2, f'min: {min_price:.2f}', 
         fontsize=12, color='darkblue', weight='bold')
plt.text(0.1, mean_price + offset, f'avg: {mean_price:.2f}', 
         fontsize=12, color='red', weight='bold')

plt.title('haidian', fontsize=16, weight='bold')
plt.ylabel('total_price', fontsize=14)
plt.xlabel('house', fontsize=14)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()

print("\n" + "="*50)
print("总价分布统计摘要")
print("="*50)
print(f"样本数量: {len(total_price):,} 套")
print(f"平均值: {mean_price:,.2f} 元")
print(f"中位数: {median_price:,.2f} 元")
print(f"标准差: {total_price.std():,.2f} 元")
print(f"最小值: {min_price:,.2f} 元")
print(f"最大值: {max_price:,.2f} 元")
print(f"第一四分位数(Q1): {q1:,.2f} 元")
print(f"第三四分位数(Q3): {q3:,.2f} 元")
print(f"四分位距(IQR): {q3-q1:,.2f} 元")
print("="*50)