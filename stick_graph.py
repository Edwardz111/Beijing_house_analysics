import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 读取CSV文件
df = pd.read_csv('dongcheng.csv')

# 清理户型数据
df['户型'] = df['户型'].fillna('Unknown').astype(str)

def convert_layout_to_english(layout_str):
    layout_str = str(layout_str).strip()
    
    #处理独栋/别墅
    if '独栋' in layout_str or '别墅' in layout_str:
        return 'Villa'
    
    # 处理室厅卫格式
    import re
    pattern = r'(\d+)\s*室\s*(\d+)\s*厅\s*(\d*)\s*卫?'
    match = re.match(pattern, layout_str)
    
    if match:
        rooms = match.group(1)  # 室
        halls = match.group(2)  # 厅
        baths = match.group(3)  # 卫（可能为空）
        
        if baths and baths != '':
            return f'{rooms}BR-{halls}LR-{baths}BA'
        else:
            return f'{rooms}BR-{halls}LR'
    
    return layout_str.replace('室', 'Room').replace('厅', 'Hall').replace('卫', 'Bath')

# 转换户型标签
df['Layout_EN'] = df['户型'].apply(convert_layout_to_english)

layout_counts = df['Layout_EN'].value_counts().sort_index()

# 计算总房源数（移到前面）
total = len(df)

# 设置绘图样式
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.style.use('seaborn-v0_8')

fig, ax = plt.subplots(figsize=(14, 8))
bars = ax.bar(layout_counts.index, layout_counts.values, 
              color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E2', '#F8B739', '#52C234'],
              alpha=0.85, edgecolor='black', linewidth=0.5)

ax.set_title('Property Layout Distribution Analysis', fontsize=18, weight='bold', pad=20)
ax.set_xlabel('Property Layout (BR=Bedroom, LR=Living Room, BA=Bathroom)', fontsize=13, weight='bold')
ax.set_ylabel('Number of Properties (Units)', fontsize=13, weight='bold')


plt.xticks(rotation=45, ha='right', fontsize=10)

#在柱子上方显示具体数值
for bar, count in zip(bars, layout_counts.values):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + max(layout_counts.values) * 0.01,
            f'{count} units\n({count/total*100:.2f}%)',
            ha='center', va='bottom', fontsize=9, weight='bold')

# 添加网格线
ax.grid(axis='y', linestyle='--', alpha=0.7, linewidth=0.5)

# 添加数据总计信息
fig.text(0.95, 0.95, f'Total Properties: {total:,}', 
         ha='right', va='top', fontsize=12, weight='bold',
         bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.8))


plt.tight_layout()
plt.show()
