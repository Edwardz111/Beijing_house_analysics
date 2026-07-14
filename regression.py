import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 读取四个城区的数据
file_paths = {
    'hadian': 'haidian.csv',
    'huairou': 'huairou.csv', 
    'dongcheng': 'dongcheng.csv',
    'tongzhou': 'tongzhou.csv'
}

all_data = []

for district, file_path in file_paths.items():
    try:
        df = pd.read_csv(file_path)
        df['城区'] = district 
        df['面积(㎡)'] = pd.to_numeric(df['面积(㎡)'], errors='coerce')
        df['总价(万)'] = pd.to_numeric(df['总价(万)'], errors='coerce')
        
        # 移除缺失值和异常值
        df_clean = df.dropna(subset=['面积(㎡)', '总价(万)'])
        df_clean = df_clean[(df_clean['面积(㎡)'] > 0) & (df_clean['总价(万)'] > 0)]
        
        df_clean = df_clean[
            ~((df_clean['面积(㎡)'] > 2000) & (df_clean['总价(万)'] < 100)) &
            ~((df_clean['总价(万)'] > 10000) & (df_clean['面积(㎡)'] < 50))
        ]
        
        all_data.append(df_clean)
        print(f"{district}区: 读取 {len(df)} 条，清理后 {len(df_clean)} 条")
        
    except FileNotFoundError:
        print(f"警告: {file_path} 文件未找到")
    except Exception as e:
        print(f"读取 {file_path} 时出错: {e}")

# 合并所有数据
if all_data:
    combined_df = pd.concat(all_data, ignore_index=True)
    
    plt.figure(figsize=(14, 10))
    sns.set_style("whitegrid")
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'] 
    
    g = sns.lmplot(
        data=combined_df,
        x='面积(㎡)',
        y='总价(万)',
        hue='城区',
        palette=colors,
        height=8,
        aspect=1.2,
        scatter_kws={'alpha': 0.6, 's': 50},
        line_kws={'linewidth': 2},
        ci=95
    )
    
    g.set_axis_labels('space (square metre)', 'total ', fontsize=12)
    g.fig.suptitle('北京四城区二手房面积与总价关系回归分析', fontsize=16, y=1.02)
    
    #相关系数注释
    for i, district in enumerate(['haidian', 'huairou', 'dongcheng', 'tongzhou']):
        district_data = combined_df[combined_df['城区'] == district]
        if not district_data.empty:
            corr = district_data['面积(㎡)'].corr(district_data['总价(万)'])

    g._legend.set_title('城区')
    g._legend.set_bbox_to_anchor([1.02, 0.7])
    
    plt.tight_layout()
    plt.show()