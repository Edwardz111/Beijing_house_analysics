import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('huairou.csv')

# 清理和整理朝向数据
df['朝向'] = df['朝向'].fillna('未知').astype(str)

#合并
def simplify_orientation(ori):
    ori = str(ori)
    if '南北' in ori:
        return '南北向'
    elif '东南' in ori:
        return '东南向'
    elif '西南' in ori:
        return '西南向'
    elif '东北' in ori:
        return '东北向'
    elif '西北' in ori:
        return '西北向'
    # 再检查单一朝向
    elif ori.startswith('南') or '南向' in ori:
        return '南向'
    elif ori.startswith('北') or '北向' in ori:
        return '北向'
    elif ori.startswith('东') or '东向' in ori:
        return '东向'
    elif ori.startswith('西') or '西向' in ori:
        return '西向'
    else:
        return '其他'

df['朝向简化'] = df['朝向'].apply(simplify_orientation)

# 统计各朝向数量
orientation_counts = df['朝向简化'].value_counts()

# 只显示主要朝向，合并少量朝向
threshold = 20  # 合并数量小于20的朝向
mask = orientation_counts < threshold
if mask.any():
    # 将少量朝向合并为"其他"
    other_count = orientation_counts[mask].sum()
    orientation_counts = orientation_counts[~mask]
    if other_count > 0:
        orientation_counts['其他'] = other_count

#重新排
common_order = ['南北向', '南向', '东南向', '西南向', '东向', '北向', '东北向', '西向', '西北向', '其他']
orientation_counts = orientation_counts.reindex([o for o in common_order if o in orientation_counts.index])

#设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 创建图形
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 9))

total = orientation_counts.sum()
percentages = (orientation_counts / total * 100).round(2)

# 绘制饼图 - 修复：使用lambda函数
colors = ['#FF9999', '#66B2FF', '#99FF99', '#FFCC99', '#FF99CC', '#99CCFF', '#FF6666', '#66FF99', '#FFCC66', '#CC99FF']

wedges, texts, autotexts = ax1.pie(
    orientation_counts,
    labels=orientation_counts.index,
    autopct=lambda pct: f'{pct:.2f}%\n({int(pct/100.*total)}套)',  # 修复此参数
    startangle=90,
    colors=colors[:len(orientation_counts)],
    textprops={'fontsize': 11, 'weight': 'bold'},
    explode=[0.05 if pct > 30 else 0.02 if pct > 20 else 0 for pct in percentages]
)

# 美化饼图
ax1.set_title('房源朝向分布饼图\n(总房源数: {:,}套)'.format(total), 
              fontsize=16, weight='bold', pad=20)

plt.tight_layout()
plt.show()