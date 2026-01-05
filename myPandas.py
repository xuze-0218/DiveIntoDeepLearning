import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

# a1= pd.Series(np.arange(6), index=['a','b','c','d','e','f'])
# # print(a1)
# a2=pd.Series({'a':1,'b':2,'c':3,'d':4})
# # print(a2)
# print(a1.index)
# print(a2.values)
# print(a1['c'])

# b1 = pd.DataFrame(np.random.randn(2, 3), index=['a1', 'a2'])  # 从标准正态分布中返回2*3的数据
# # print(b1)
# b2 = np.random.randint(40, 100, [10, 5])
# # print(b2)
# stus = [f'学生{i}' for i in range(b2.shape[0])]
# b3 = pd.DataFrame(b2, index=stus, columns=['语文', '数学', '英语', '物理', '化学'])
# # print(b3)
# # print(b3.index)
# # print(b3.columns)
# # print(b3.head(4))
# # print(b3.tail(4))
#
# stu = [[f'同学{i}' for i in range(b2.shape[0])]]
# b3.index = stu  # 只能整体修改
# # print(b3)
# #
# # b3.reset_index(drop=True, inplace=True) #重设索引
# # print(b3)
#
# b4 = b3.set_index(keys='数学')  # 以某列为索引
# # print(b4)
#
# b5 = b3.set_index(keys=['语文', '数学'])
# # print(b5)
# # print(b5.index)
# # print(b5.index.levels)  # multiIndex
#
# arrays=[[1,1,2,3],['r','b','r','y']]
# c1= pd.MultiIndex.from_arrays(arrays,names=['nums','color'])
# print(c1)

#
# data = {
#     "姓名": ["张三", "李四", "王五", "赵六", "钱七", "孙八"],
#     "性别": ["男", "男", "女", "男", "女", "女"],
#     "年龄": [18, 19, 18, 20, 19, 18],
#     "数学成绩": [92.5, 88.0, 95.0, 79.5, 90.0, 86.5],
#     "语文成绩": [89.0, 93.5, 87.0, 85.5, 91.0, 94.0],
#     "是否及格": ["是", "是", "是", "是", "是", "是"]
# }
#
# # 转换为Pandas DataFrame（数据表格格式）
# df_test = pd.DataFrame(data)
# df_test.to_csv("test.csv", index=False,encoding="utf-8")

f = pd.read_csv('test.csv')
# print(f.head())
# f.drop('性别' ,axis=1,inplace=True)
# print(f.head())
#
# d1= f['数学成绩'][3]    #索引顺序是先列后行
# # d2= f[3]['数学成绩']  #不支持
# print(d1)
# d3= f.loc[3,'数学成绩'] #先行后列
# print(d3)
# d4=f.iloc[:3,:3]
# print(d4)
#
# d5=f.loc[f.index[0:4],['年龄','语文成绩']]
# # d6=f.loc[f.index[0:4],'年龄':]
# d7=f.iloc[0:4,f.columns.get_indexer(['姓名','数学成绩'])]
# print(d5)
# # print(d6)
# print(d7)


print(f["数学成绩"])
# f["数学成绩"]=100
print(f)
# s= f.sort_values(by=['年龄','数学成绩'],ascending=True)
# print(s)
# si= f.sort_index(ascending=False)
# print(si)

# a1= f["数学成绩"].add(10)
# print(a1)
# a2 =f[(f['数学成绩']>80) &(f['数学成绩']<90)]
# a3= f.query('数学成绩>80 & 数学成绩 <90')
a4 = f[f['数学成绩'].isin(values=[80, 90, 95])]
# print(a2)
# print(a3)
# print(a4)

su = f['数学成绩'].cumsum().plot()  # 累计求和
plt.show()
# print(su)

app= f[['数学成绩','语文成绩']].apply(lambda x:x.max()-x.min(),axis=0)
print(app)