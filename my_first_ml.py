#导入我们需要的工具
from sklearn.datasets import load_iris 
#这个load_iris函数是sklearn库中自带的一个函数，可以用来加载鸢尾花数据集
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt
#这个DecisionTreeClassifier是sklearn库中一个决策树分类器的类，我们将用它来训练我们的模型
from sklearn.model_selection import train_test_split
#这个train_test_split函数是sklearn库中一个函数，可以用来将数据集分成训练集和测试集
from sklearn.metrics import accuracy_score
#这个accuracy_score函数是sklearn库中一个函数，可以用来计算模型的准确

# 1.加载数据
print("正在加载数据...")
iris = load_iris()
X=iris.data  #特征矩阵 ()
y=iris.target #目标标签 (0,1,2 分别代表三种不同的鸢尾花)

# 2.划分数据集
# test_size=0.2 表示将数据集的20%作为测试集，剩下的80%作为训练集
X_train, X_test, y_train, y_test= train_test_split(X,y,test_size=0.2,random_state=42)

# 3.创建一个没有经验的AI模型（这里我们使用决策树分类器：是用来进行分类任务的）
model = DecisionTreeClassifier()

# 4.训练模型
print("正在训练模型...")
#这行代码的作用是用训练数据（X_train和y_train）来训练我们的决策树分类器模型。
# 通过调用model.fit()方法，我们让模型学习训练数据中的特征和对应的标签之间的关系，
# 以便它能够在未来对新的数据进行预测。
model.fit(X_train,y_train)

# 5.让模型预测测试集的数据
print("正在进行预测...")
#这行代码的作用是使用训练好的模型来对测试集的数据进行预测。
#通过调用model.predict()方法，我们将测试集的特征数据（X_test）输入到模型中，
#模型会根据它在训练过程中学到的知识来预测对应的标签
predictions = model.predict(X_test)

# 6.评估模型的准确率
accuracy = accuracy_score(y_test, predictions)
print(f"模型的准确率是: {accuracy:.2f}")

# 7. 画出 AI 脑海中的“思路树”
print("正在绘制 AI 大脑中的决策树...")

# 设置图片大小和高清显示
plt.figure(figsize=(12, 8), dpi=150)

# 画树
plot_tree(model, 
          feature_names=iris.feature_names,  # 特征名字（花瓣长宽等）
          class_names=iris.target_names,     # 分分类名字（鸢尾花品种）
          filled=True,                       # 给框框加上颜色
          rounded=True)                      # 边框圆角

plt.title("AI 学习到的鸢尾花分类逻辑")
plt.show() # 展示图片