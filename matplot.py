import matplotlib.pyplot as plt
import random
from pylab import mpl
import numpy as np

mpl.rcParams['font.sans-serif'] = ['SimHei'] # 解决中文显示乱码问题
plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示异常问题
####  1、单坐标系
# x = range(60)
# y_shanghai = [random.uniform(15, 18) for i in x]
# y_beijing = [random.uniform(1, 3) for j in x]
# # print(y_shanghai)
# 创建画布
# plt.figure(figsize=(20, 8), dpi=100)
# x_ticks_label = [f"11点{i}分" for i in x]
# y_ticks_label = range(40)
#
# # plt.xticks(x_ticks_label[::5])  坐标刻度不可以直接通过字符串进行修改
# plt.xticks(x[::5], x_ticks_label[::5])
# plt.yticks(y_ticks_label[::5])
# plt.grid(True, linestyle='--', color='k', alpha=0.5)
# plt.xlabel("时间")
# plt.ylabel("温度")
# plt.title("某城市中午11点温度变化", fontsize=20)
# plt.plot(x, y_shanghai, label="shanghai")
# plt.plot(x, y_beijing, color='red', linestyle='--', label="beijing")
# plt.legend(loc="best")
# plt.savefig("test.png")
# plt.show()  # show会释放figure资源，保存放在该函数之前

###  2、多坐标系
# x = range(60)
# y_shanghai = [random.uniform(15, 18) for i in x]
# y_beijing = [random.uniform(1, 3) for j in x]
# #创建画布
# fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(20, 8), dpi=100)
# axes[0].plot(x, y_shanghai, label="shanghai")
# axes[1].plot(x, y_beijing, color='red', linestyle='--', label="beijing")
# x_ticks = [f"11点{i}分" for i in x]
# y_ticks = range(40)
# axes[0].set_xticks(x[::5])
# axes[0].set_yticks(y_ticks[::5])
# axes[0].set_xticklabels(x_ticks[::5])
# axes[1].set_xticks(x[::5])
# axes[1].set_xticklabels(x_ticks[::5])
# axes[1].set_yticks(y_ticks[::5])
# axes[0].grid(True, linestyle='--', color='k', alpha=0.5)
# axes[1].grid(True, linestyle='-', color='r', alpha=0.5)
# axes[0].legend(loc=0)
# axes[1].legend(loc=0)
# axes[0].set_xlabel("时间")
# axes[0].set_ylabel("温度")
# axes[0].set_title("某城市中午11点温度变化", fontsize=20)
# axes[1].set_xlabel("时间")
# axes[1].set_ylabel("温度")
# axes[1].set_title("某城市中午11点温度变化", fontsize=20)
# plt.show()

# x = np.linspace(-10, 10, 1000)
# y = np.sin(x)
# plt.figure(figsize=(20, 8), dpi=100)
# plt.plot(x, y)
# plt.grid(True)
# plt.show()

# 点状图
x = np.arange(100)
noise = np.random.normal(2, 10, 100)
y = 5 * x + 1.1 + noise
plt.figure(figsize=(20, 8), dpi=100)
plt.xlabel("x")
plt.ylabel("y = 5x + 1.1")
plt.title("带高斯噪声的线性趋势图")
plt.scatter(x, y)
plt.show()


# 柱状图
x_labels = ["产品A", "产品B", "产品C", "产品D", "产品E"]
y_values1 = [35, 48, 29, 52, 41]  # 第一组数据（上半年销量）
y_values2 = [42, 55, 36, 49, 48]  # 第二组数据（下半年销量）
x = np.arange(len(x_labels))  # 生成横轴数值索引（0,1,2,3,4）
width = 0.35  # 每组柱子的宽度（两组柱子总宽度<1，避免重叠）

# 2. 绘制多组柱状图
fig, ax = plt.subplots(figsize=(12, 6), dpi=100)
bars1 = ax.bar(
    x=x - width/2,  # 第一组柱子左移（宽度的一半），居中对齐
    height=y_values1,
    width=width,
    label="上半年",
    color="#2196F3",
    alpha=0.8
)
bars2 = ax.bar(
    x=x + width/2,  # 第二组柱子右移（宽度的一半），居中对齐
    height=y_values2,
    width=width,
    label="下半年",
    color="#FF9800",
    alpha=0.8
)

# 3. 图表配置与标注
ax.set_title("各产品上下半年销量对比", fontsize=16, pad=20)
ax.set_xlabel("产品类别", fontsize=12)
ax.set_ylabel("销量（单位：件）", fontsize=12)
ax.set_xticks(x)  # 设置横轴刻度位置
ax.set_xticklabels(x_labels)  # 替换横轴刻度为类别标签
ax.grid(axis="y", alpha=0.3, linestyle="--")
ax.legend(loc="upper left", fontsize=10)  # 显示图例（区分两组数据）

# 4. 为两组柱子添加数值标签
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width()/2,
            height + 1,
            f"{height}",
            ha="center",
            va="bottom",
            fontsize=9
        )

ax.set_ylim(0, max(max(y_values1), max(y_values2)) + 10)
plt.tight_layout()
plt.show()