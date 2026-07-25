# Code Implementation

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/scikit--learn-Machine%20Learning-orange?logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/Status-Learning%20Notes-brightgreen" alt="Status">
</p>

## 项目简介

本仓库用于记录我在学习 Python 数据分析、科学计算、数据可视化、传统机器学习、图分析和智能优化算法时编写的示例代码。

仓库中的代码以知识点练习和独立脚本为主，主要目的是：

* 熟悉常用 Python 数据科学库的 API；
* 理解常见算法的输入、输出和基本使用流程；
* 通过小型案例验证所学内容；
* 保存可供后续复习和查阅的代码；
* 为进一步学习机器学习和深度学习打下基础。

> 本仓库属于个人学习记录，并不是完整的软件项目或通用算法框架。部分代码侧重知识点演示，没有经过完整的工程化封装和性能优化。

---

## 主要内容

| 目录                               | 主要内容                                       |
| -------------------------------- | ------------------------------------------ |
| [`networkx库`](./networkx库)       | 图的创建、属性管理、图算法、高级图分析和交通网络优化                 |
| [`pandas用法`](./pandas用法)         | Pandas 基础、数据导入与保存、数据清洗和缺失值处理               |
| [`scipy用法`](./scipy用法)           | 数值计算、插值、拟合、规划问题和背包问题                       |
| [`seaborn绘图`](./seaborn绘图)       | 使用 Seaborn、Matplotlib 和 Titanic 数据集进行可视化练习 |
| [`优化算法`](./优化算法)                 | 遗传算法、粒子群、模拟退火、蚁群和差分进化                      |
| [`机器学习-sklearn`](./机器学习-sklearn) | 数据预处理、分类、回归、聚类、降维和模型评估                     |

---

## 目录结构

```text
Code-implementation/
├── networkx库/
│   ├── 创建和操作图.py
│   ├── 图的属性和元数据.py
│   ├── 图的分析和算法.py
│   ├── 高级图分析.py
│   └── 交通网络优化.py
│
├── pandas用法/
│   ├── pandas基础.py
│   ├── pandas数据导入与保存.py
│   ├── pandas数据清洗.py
│   ├── pandas缺失值处理.py
│   ├── 缺失值处理实例：高相关性填充.py
│   ├── test.csv
│   └── titanic.csv
│
├── scipy用法/
│   ├── SciPy基础用法.py
│   ├── scipy插值.py
│   ├── 二维插值.py
│   ├── 最小二乘法拟合函数.py
│   ├── 线性总和分配问题.py
│   ├── 线性规划.py
│   ├── 非线性规划.py
│   └── 背包问题/
│       ├── 01规划问题.py
│       └── 混合整数线性规划.py
│
├── seaborn绘图/
│   ├── 基础.py
│   ├── 图1.py
│   ├── 图2.py
│   ├── 图3.py
│   ├── 图4.py
│   ├── 图5.py
│   ├── 图六.py
│   ├── 图7.py
│   ├── 图8.py
│   └── titanic.csv
│
├── 优化算法/
│   ├── 遗传算法.py
│   ├── 粒子群算法.py
│   ├── 模拟退火算法.py
│   ├── 蚁群算法.py
│   ├── 差分进化算法.py
│   └── 差分进化手动实现.py
│
├── 机器学习-sklearn/
│   ├── 数据预处理和特征工程/
│   ├── 决策树/
│   ├── 随机森林/
│   ├── 逻辑回归/
│   ├── 线性非线性回归/
│   ├── 聚类算法/
│   └── 降维算法PCA与SVD/
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 模块说明

### 1. NetworkX 图分析

[`networkx库`](./networkx库) 目录记录了 NetworkX 的基础用法和部分图分析案例，主要包括：

* 创建无向图和有向图；
* 添加、删除和访问节点与边；
* 设置节点、边和图的属性；
* 使用常见图算法分析网络结构；
* 进行更复杂的图结构分析；
* 使用图模型表示和分析交通网络问题。

该目录适合用于学习图论算法在 Python 中的基本表达方式。

---

### 2. Pandas 数据处理

[`pandas用法`](./pandas用法) 目录记录了 Pandas 的常见数据处理操作，主要包括：

* `Series` 和 `DataFrame` 的基本使用；
* CSV 文件的读取与保存；
* 行、列和索引操作；
* 数据筛选、修改和排序；
* 重复值与异常数据处理；
* 缺失值检测、删除和填充；
* 根据变量相关性进行缺失值填充。

目录中保留了 `test.csv` 和 `titanic.csv`，用于配合相关脚本运行。

---

### 3. SciPy 科学计算

[`scipy用法`](./scipy用法) 目录记录了 SciPy 在数值计算和优化问题中的基本使用方式，包括：

* SciPy 基础接口；
* 一维插值和二维插值；
* 最小二乘函数拟合；
* 线性总和分配问题；
* 线性规划；
* 非线性规划；
* 0-1 规划；
* 混合整数线性规划。

该目录中的代码主要用于理解如何将数学优化问题转换成可以由程序求解的目标函数、变量和约束条件。

---

### 4. Seaborn 数据可视化

[`seaborn绘图`](./seaborn绘图) 目录保存了数据可视化练习代码，主要使用：

* Seaborn；
* Matplotlib；
* Pandas；
* Titanic 数据集。

相关脚本用于练习常见图表、图例、坐标轴、标题、数据分组和图形布局等操作。

这些文件以绘图结果为导向，适合逐个运行并观察不同参数对图表效果的影响。

---

### 5. 智能优化算法

[`优化算法`](./优化算法) 目录包含多个经典智能优化算法的示例：

| 算法    | 英文名称                            | 基本思想                    |
| ----- | ------------------------------- | ----------------------- |
| 遗传算法  | Genetic Algorithm，GA            | 模拟选择、交叉和变异过程搜索最优解       |
| 粒子群算法 | Particle Swarm Optimization，PSO | 通过粒子个体经验和群体经验更新搜索位置     |
| 模拟退火  | Simulated Annealing，SA          | 以一定概率接受较差解，从而避免过早陷入局部最优 |
| 蚁群算法  | Ant Colony Optimization，ACO     | 利用信息素更新机制搜索较优路径         |
| 差分进化  | Differential Evolution，DE       | 通过种群差分变异和交叉操作搜索最优解      |

其中同时保留了差分进化算法的库函数调用版本和手动实现版本，便于对照算法内部过程。

---

### 6. scikit-learn 机器学习

[`机器学习-sklearn`](./机器学习-sklearn) 是仓库中内容较多的模块，主要覆盖传统机器学习的基础流程。

#### 数据预处理与特征工程

包括：

* 数据无量纲化；
* 标准化与归一化；
* 数据二值化与分段；
* 类别编码和哑变量；
* 缺失值处理。

#### 决策树

包括：

* 决策树分类器的基本使用；
* 模型训练和预测；
* 决策树参数；
* 剪枝参数；
* 决策树案例。

#### 随机森林

包括：

* 随机森林分类器的基本使用；
* 乳腺癌数据集导出；
* 随机森林参数调整；
* 在乳腺癌数据集上的调参案例。

#### 逻辑回归

主要记录逻辑回归中的正则化参数：

* `penalty`；
* 正则化强度参数 `C`。

#### 线性与非线性回归

包括：

* 多元线性回归；
* 多项式回归；
* 回归模型评估指标。

#### 聚类算法

包括：

* 聚类算法基础；
* 常见聚类参数；
* 聚类结果评估指标。

#### PCA 与 SVD

包括：

* PCA 的基本属性和接口；
* `n_components` 参数；
* `svd_solver` 参数；
* PCA 对手写数字数据集的降维；
* 使用 PCA 进行噪声过滤。

---

## 环境配置

建议使用 Python 3.10 或 Python 3.11。

### 1. 克隆仓库

```bash
git clone https://github.com/cuiyy104/Code-implementation.git
cd Code-implementation
```

### 2. 创建虚拟环境

使用 Conda：

```bash
conda create -n code-implementation python=3.10
conda activate code-implementation
```

或者使用 Python 自带的 `venv`：

```bash
python -m venv .venv
```

Windows PowerShell 激活虚拟环境：

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD 激活虚拟环境：

```cmd
.venv\Scripts\activate.bat
```

Linux 或 macOS 激活虚拟环境：

```bash
source .venv/bin/activate
```

### 3. 安装依赖

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

部分决策树可视化代码可能还需要在操作系统中单独安装 Graphviz，并将其可执行文件目录添加到环境变量。

---
