import pandas as pd
import numpy as np

df = pd.read_csv('haidian-complete.csv')
print(f"原始数据形状: {df.shape}")
print(df.isnull().sum())

duplicate_rows = df.duplicated().sum()
print(f"完全重复的行数: {duplicate_rows}")
duplicate_links = df['详情链接'].duplicated().sum()
print(f"重复详情链接数: {duplicate_links}")

area_small = (df['面积(㎡)'] < 10).sum()
print(f"面积小于10㎡的记录数: {area_small}")

#异常面积数据
print("\n面积小于10㎡的异常数据:")
print(df[df['面积(㎡)'] < 10][['标题', '小区名', '面积(㎡)', '总价(万)']].head())

#删除面积小于10的记录
df_cleaned = df[df['面积(㎡)'] >= 10].copy()
print(f"删除面积<10的记录后: {df.shape[0]} -> {df_cleaned.shape[0]} 行")

#删除重复记录（保留第一条）
df_cleaned = df_cleaned.drop_duplicates(subset=['详情链接'], keep='first')
print(f"去重后: {df_cleaned.shape[0]} 行")

#处理缺失值
print("\n清洗后缺失值:")
print(df_cleaned.isnull().sum())

#对于数值型列，检查是否有缺失值需要处理，中位数填充
numeric_columns = ['总价(万)', '单价(元/㎡)', '面积(㎡)']
for col in numeric_columns:
    missing_count = df_cleaned[col].isnull().sum()
    if missing_count > 0:
        print(f"列 '{col}' 有 {missing_count} 个缺失值")
        df_cleaned[col].fillna(df_cleaned[col].median(), inplace=True)

#对于文本列，用"未知"填充
text_columns = ['户型', '朝向', '楼层', '中介姓名']
for col in text_columns:
    if df_cleaned[col].isnull().sum() > 0:
        df_cleaned[col].fillna('未知', inplace=True)

print("\n最终缺失值统计:")
print(df_cleaned.isnull().sum())

#重置索引
df_cleaned = df_cleaned.reset_index(drop=True)

print(f"形状: {df_cleaned.shape}")
print(f"总行数: {len(df_cleaned)}")

#保存清洗后的数据
df_cleaned.to_csv('haidian1.csv', index=False, encoding='utf-8-sig')
print("\n清洗后的数据已保存为 'haidian.csv'")

#显示数据统计摘要
print("\n=== 数据摘要 ===")
print(df_cleaned[numeric_columns].describe())