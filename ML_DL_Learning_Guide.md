# 机器学习与深度学习入门指南

欢迎来到人工智能的世界！这份指南将帮助你理清学习路线，并包含你需要“慢慢敲”的实战代码。

## 🗺️ 第一部分：学习路线全局观

想要入门这门技术，大致需要经历以下四个阶段：

### 1. 基础工具库三剑客 (数据处理)
- **NumPy**: 进行矩阵和数值计算（AI 的基础是数学运算）。
- **Pandas**: 处理表格数据（就像 Python 里的 Excel）。
- **Matplotlib / Seaborn**: 数据可视化（把数据画成折线图、柱状图，方便人眼观察）。

### 2. 传统机器学习 (Scikit-Learn 框架)
- 这里是你的起点。不涉及复杂的神经网络，而是学习经典的算法。
- **核心任务**：
  - **分类** (Classification)：比如识别垃圾邮件。
  - **回归** (Regression)：比如预测房价。
  - **聚类** (Clustering)：比如用户画像分组。

### 3. 深度学习基础 (PyTorch 框架)
- 掌握了传统机器学习的套路后，开始学习**神经网络 (Neural Networks)**。
- PyTorch 是目前学术界和工业界最流行、最对新手友好的框架。

### 4. 具体落地应用 (CV 与 NLP)
- **计算机视觉 (CV)**: 让机器看懂图片（如人脸识别、自动驾驶），核心模型是 CNN (卷积神经网络)。
- **自然语言处理 (NLP)**: 让机器理解文本（如 ChatGPT），核心模型是 RNN 和 Transformer。

---

## 💻 第二部分：第一个实战代码

作为你的第一站，我们将从**传统机器学习**开始，使用的是全球最流行的基础库：`scikit-learn`。这个代码将演示一个经典的 AI 任务：**教计算机认识鸢尾花 (Iris)**。

### 准备环境
在终端中激活你的环境（例如 `ml_env`），然后安装必需的库：
```bash
pip install scikit-learn
```

### 实战代码练习
新建一个文件命名为 `my_first_ml.py`，请**千万不要复制粘贴**，一句一句地敲下面这些代码：

```python
# 导入我们需要用到的工具
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. 准备数据
print("正在加载鸢尾花数据...")
iris = load_iris()
X = iris.data    # 特征矩阵 (花瓣的长度、宽度等 4 个特征)
y = iris.target  # 目标标签 (0, 1, 2 分别代表三种不同的鸢尾花)

# 2. 划分“平常练习题”和“期末考试题”
# test_size=0.2 表示 80% 的数据用来训练，20% 用来测试
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. 创建一个没有经验的 AI 模型 (这里我们使用一种叫“决策树”的算法)
model = DecisionTreeClassifier()

# 4. 训练模型 (让 AI 学习特征和标签之间的规律)
print("AI 正在努力学习中...")
model.fit(X_train, y_train)

# 5. 考试环节：让模型预测测试集的数据
print("开始进行期末考试预测...")
predictions = model.predict(X_test)

# 6. 对答案，打分数
accuracy = accuracy_score(y_test, predictions)
print(f"模型的考试准确率是: {accuracy * 100:.2f}%")
```

---

## 🧠 第三部分：代码核心逻辑解析

不论你的 AI 代码有多长，核心逻辑**永远是这五个步骤**：

1. **准备特征 (X) 和标签 (y)**：
   你要教小孩认苹果，得拿个苹果给他看（这叫**特征 X**），然后告诉他这叫苹果（这叫**标签 y**）。
2. **划分训练集与测试集**：
   为了防止 AI “死记硬背”，我们必须扣下一部分数据作为。`train` 就是课后作业，`test` 就是期末考卷。
3. **初始化模型 (Model)**：
   相当于找了一个大脑一片空白的学生。这里我们用的 `DecisionTreeClassifier`（决策树分类器），它的思考方式像我们在玩“20个问题”游戏。
4. **训练 (Fit)**：
   **这是机器学习最核心的单词 `fit`（拟合/训练）**。把作业 (`X_train` 和 `y_train`) 给模型，让它找规律。
5. **预测 (Predict) 和评估**：
   把没见过的考卷 (`X_test`) 给它，让它算出答案，然后用真实答案去评估它的准确率。

---

## 🛠️ 常用 conda 命令速查

- 创建环境: `conda create -n env_name python=3.9`
- 激活环境: `conda activate env_name`
- 退出环境: `conda deactivate`
- 查看环境列表: `conda env list` 或 `conda info --envs`
- 查看已安装的包: `conda list`

---

## 📌 第四部分：机器学习完整流程速览

当你做任何一个机器学习项目时，基本都遵循下面这条流水线：

1. **理解问题**：这是分类还是回归？评价指标是什么？
2. **收集与清洗数据**：处理缺失值、异常值，保证数据质量。
3. **特征工程**：提取有用的信息（比如把日期拆成“年/月/日”）。
4. **训练与验证**：划分训练集和验证集，避免过拟合。
5. **评估与解释**：看指标是否合格，理解模型决策。
6. **部署与迭代**：上线后持续观察效果并更新。

---

## 📈 第五部分：常见评估指标（必学）

不同任务使用不同指标：

### 分类任务
- **准确率 (Accuracy)**：预测对的比例。
- **精确率 (Precision)**：预测为正例里，真正正例的比例。
- **召回率 (Recall)**：真正正例里，被预测出来的比例。
- **F1 分数**：精确率和召回率的平衡综合值。

### 回归任务
- **MSE / RMSE**：误差平方平均值，越小越好。
- **MAE**：绝对误差平均值，更直观。
- **R2 分数**：拟合程度的指标，越接近 1 越好。

---

## 🌳 第六部分：可视化模型思维（决策树）

你已经成功跑出决策树了！现在你知道它其实就是一堆 if-else 规则。想进一步尝试：

**练习建议**：
1. 改变 `test_size`，看看准确率是否变化。
2. 给 `DecisionTreeClassifier` 加上 `max_depth=3`，观察树是否变浅。
3. 比较不同深度下的准确率，体会“过拟合”和“欠拟合”。

---

## 🧪 第七部分：你可以继续敲的进阶小任务

### 任务 A：手写一个“预测函数”
写一个函数 `predict_iris(petal_length, petal_width)`，接收两项特征并输出模型预测结果。

### 任务 B：换一个算法
把 `DecisionTreeClassifier` 换成 `KNeighborsClassifier` 或 `LogisticRegression`，对比准确率。

### 任务 C：手动打印“混淆矩阵”
学习 `confusion_matrix`，看模型到底错在哪里。

---

## 📘 第八部分：Jupyter Notebook 和 Python 脚本怎么配合？

一个非常常见的工作习惯是：

1. **在 Notebook 里试验**：快速试错、画图、调参数。
2. **整理成脚本**：把最终有效的代码清理成 `.py` 文件。
3. **形成小项目结构**：未来你可以把代码拆成 `train.py`、`evaluate.py` 等模块。

---

## ✅ 小结：你已经跨过最关键的门槛

你已经完成了机器学习入门最重要的三步：
1. 配置环境。
2. 训练模型。
3. 可视化理解模型。

接下来只需要继续“慢慢敲”，你会越来越熟练。什么时候想继续升级（比如写一个小模型识别手写数字），随时告诉我。
