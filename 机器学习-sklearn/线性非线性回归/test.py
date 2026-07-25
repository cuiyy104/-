import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.preprocessing import PolynomialFeatures as PF
import pandas as pd
import os

# 设置随机数种子，保证可复现
rnd = np.random.RandomState(42)
# 在区间 [-3, 3) 上随机生成 100 个数作为 X（一维数组）
X = rnd.uniform(-3, 3, size=100)
# 生成 y：以 sin(X) 为真实函数并加入一部分高斯噪声
y = np.sin(X) + rnd.normal(size=len(X)) / 3

# 可视化：先画散点观察数据分布
plt.scatter(X, y, marker='o', c='k', s=20)
plt.title('Generated data (X vs y)')
plt.xlabel('X')
plt.ylabel('y')
plt.show()

# 将 X 整形为 n 行 1 列（很多 sklearn API 期望二维特征矩阵）
X = X.reshape(-1, 1)

# 为了保存到文件，通常我们希望把每一行表示为一个样本的一条记录：
# 所以把 X 展平成一维（和 y 对齐），构造一个 DataFrame
X_flat = X.ravel()
# 确保 y 是 numpy 数组或可迭代对象
y_arr = np.asarray(y)

# 构造 DataFrame，列名分别为 'X' 和 'y'
df = pd.DataFrame({'X': X_flat, 'y': y_arr})

# 目标文件名（xlsx），保存到当前脚本所在目录
out_xlsx = os.path.join(os.path.dirname(__file__), 'generated_data.xlsx')
out_csv = os.path.join(os.path.dirname(__file__), 'generated_data.csv')

# 尝试使用 openpyxl 引擎写入 Excel（.xlsx）。若未安装 openpyxl，则降级保存为 CSV 并提示用户。
try:
    import openpyxl  # noqa: F401
    # 指定 engine='openpyxl' 可以避免 pandas 在某些环境下抛出警告
    df.to_excel(out_xlsx, index=False, engine='openpyxl')
    print(f"已保存到 Excel 文件：{out_xlsx}")
except Exception as e:
    # 如果 openpyxl 不可用或保存失败，回退为 CSV 格式
    df.to_csv(out_csv, index=False)
    print("未能写入 .xlsx（可能未安装 openpyxl），已备份为 CSV：{}".format(out_csv))
    print("错误信息：", e)

# 如果你确实想保存为 .xlsx，请在终端运行：
# pip install openpyxl
