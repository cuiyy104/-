import os
from sklearn.datasets import load_breast_cancer
import pandas as pd

# 加载数据集
data = load_breast_cancer()
print(data.data.shape)
print(data.target)
print(data.target_names)
print(data.feature_names)