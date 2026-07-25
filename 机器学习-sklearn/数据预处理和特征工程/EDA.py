from sklearn.preprocessing import LabelEncoder
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 支持中文显示

# 1. 读取数据
fpath = r'titanic.csv'
data = pd.read_csv(fpath)
print("原始数据样例：")
print(data.head())
print("\n描述性统计：")
print(data.describe())
print("\n数据形状：", data.shape)
print("\n信息：")
print(data.info())

# 2. 缺失值概览
missing = data.isnull().sum().sort_values(ascending=False)
missing_pct = (data.isnull().mean() * 100).round(2).sort_values(ascending=False)
print("\n缺失值统计：\n", pd.concat([missing, missing_pct], axis=1, keys=['missing', 'pct']))

# 创建目录保存图表
fig_dir = "figures"
os.makedirs(fig_dir, exist_ok=True)

# 可视化：缺失热图
plt.figure(figsize=(10,6))
sns.heatmap(data.isnull(), cbar=False, yticklabels=False)
plt.title("Missing Values Heatmap")
plt.show()
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "missing_heatmap.png"))
plt.close()

# 3. 缺失值处理
# embarked 与 embark_town 使用众数填充
for col in ['embarked', 'embark_town']:
    mode = data[col].mode().iloc[0]
    data[col].fillna(mode, inplace=True)

# deck 填充 'U' 表示未知
data['deck'].fillna('U', inplace=True)

# age 使用 sex + pclass 分组中位数填充
data['age'] = data['age'].astype(float)
age_median = data.groupby(['sex', 'pclass'])['age'].median()
def fill_age(row):
    if pd.isnull(row['age']):
        return age_median.loc[(row['sex'], row['pclass'])]
    return row['age']
data['age'] = data.apply(fill_age, axis=1)
# 若仍有缺失（极少）则用总体中位数
data['age'].fillna(data['age'].median(), inplace=True)

# 4. 特征工程
data['family_size'] = data['sibsp'] + data['parch'] + 1
data['is_child'] = (data['age'] < 16).astype(int)
# 年龄分箱
data['age_bin'] = pd.cut(data['age'], bins=[0,12,18,30,50,80], labels=['0-12','13-18','19-30','31-50','51+'])

# 5. 编码
# sex 二值化
data['sex_code'] = data['sex'].map({'male':1, 'female':0}).astype(int)

# deck 使用 LabelEncoder
le_deck = LabelEncoder()
data['deck_code'] = le_deck.fit_transform(data['deck'].astype(str))

# embarked, class, who 使用 one-hot（去掉第一个以避免共线性）
data = pd.get_dummies(data, columns=['embarked','class','who','age_bin'], drop_first=True)

# alive 列与 survived 重复性高，保留 survived（若需要可映射）
# 清理不必要列（保留原始对比列可选择）
# 这里只保留部分原始列与新特征示例
cols_keep = ['survived','pclass','sex','sex_code','age','sibsp','parch','family_size','is_child',
             'fare','embark_town','deck','deck_code','alive','alone','who_woman']  # who_woman 可能不存在，后续打印会显示实际列


# 为保险，选取实际存在的列
existing_keep = [c for c in cols_keep if c in data.columns]
print("\n保留的示例列：", existing_keep)

# 6. 简单探索性分析与可视化
# 生存率按性别
plt.figure(figsize=(6,4))
sns.barplot(x='sex', y='survived', data=data)
plt.title("Survival Rate by Sex")
plt.ylabel("Survival Rate")
plt.show()
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "survival_by_sex.png"))
plt.close()

# 生存率按舱位
plt.figure(figsize=(6,4))
sns.barplot(x='pclass', y='survived', data=data)
plt.title("Survival Rate by Pclass")
plt.ylabel("Survival Rate")
plt.show()
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "survival_by_pclass.png"))
plt.close()

# 年龄分布（按是否幸存）
plt.figure(figsize=(8,5))
sns.histplot(data=data, x='age', hue='survived', bins=30, kde=False, element='step', stat='count')
plt.title("Age Distribution by Survival")
plt.show()
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "age_distribution_by_survival.png"))
plt.close()

# 票价分布按幸存与舱位（箱线图）
plt.figure(figsize=(8,6))
sns.boxplot(x='pclass', y='fare', hue='survived', data=data)
plt.title("Fare by Pclass and Survival")
plt.yscale('symlog')  # 对极端值做对数刻度显示
plt.show()
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "fare_boxplot.png"))
plt.close()

# 生存率与年龄分组
if 'age_bin_13-18' in data.columns or 'age_bin_19-30' in data.columns:
    # 使用分箱后的生存率可视化：先按年龄段计算
    # 若存在 age_bin 的 one-hot 列则从原始 age_bin 计算（之前已丢弃原列），所以重新计算便于展示
    data['age_group'] = pd.cut(data['age'], bins=[0,12,18,30,50,80], labels=['0-12','13-18','19-30','31-50','51+'])
    plt.figure(figsize=(8,4))
    sns.barplot(x='age_group', y='survived', data=data)
    plt.title("Survival Rate by Age Group")
    plt.ylabel("Survival Rate")
    plt.show()
    plt.tight_layout()
    plt.savefig(os.path.join(fig_dir, "survival_by_age_group.png"))
    plt.close()

# 相关矩阵（数值字段）
num_cols = data.select_dtypes(include=[np.number]).columns.tolist()
plt.figure(figsize=(12,10))
corr = data[num_cols].corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap='RdBu_r', center=0)
plt.title("Correlation Matrix")
plt.show()
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "correlation_matrix.png"))
plt.close()

# embarked 分布
plt.figure(figsize=(6,4))
sns.countplot(x='embark_town', data=data)
plt.title("Count by Embark Town")
plt.xticks(rotation=45)
plt.show()
plt.tight_layout()
plt.savefig(os.path.join(fig_dir, "embark_town_count.png"))
plt.close()

# 7. 输出清洗后数据（保留全部列以便进一步使用）
clean_path = "clean_titanic.csv"
data.to_csv(clean_path, index=False)
print(f"\n已保存清洗后的数据到: {clean_path}")
print(f"已保存图表到目录: {fig_dir}")

# 最后输出一部分清洗后数据预览与数据信息
print("\n清洗后数据样例：")
print(data.head())
print("\n清洗后信息：")
print(data.info())

