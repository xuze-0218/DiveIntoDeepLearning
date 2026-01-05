import numpy as np
import time
import random
import matplotlib.pyplot as plt

# a = []
# for i in range(10000000):
#     a.append(random.random())
#
# start_time1 = time.time()
# sum1 = sum(a)
# end_time1 = time.time()
# elapsed_time1 = end_time1 - start_time1
# print(f"Python列表求和耗时：{elapsed_time1:.6f} 秒")
#
# b = np.array(a)
#
# start_time2 = time.time()
# sum2 = np.sum(b)
# end_time2 = time.time()
# elapsed_time2 = end_time2 - start_time2
# print(f"NumPy数组求和耗时：{elapsed_time2:.6f} 秒")

# ones = np.ones([2, 3], dtype=np.int32)
# print(ones)
#
# zeros = np.zeros_like(ones)
# print(zeros)
#
# # 从现有数组中创建，深拷贝
# a1 = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.float32)
# print(a1)
# # 索引的形式，没有真正创建
# a2=np.asarray(a1)
# print(a2)
#
# # 等差数列
# b1= np.linspace(0,100,11)    #指定数量
# print(b1)
# b2= np.arange(0,50,2)     #指定步长
# print(b2)
# b3 =np.logspace(0,2,3,base=2)
# print(b3)


#正态分布
# x = np.random.normal(loc=0, scale=1, size=100000)

# plt.figure(figsize=(20,8),dpi=100)
# plt.hist(x, bins=100)
# plt.show()

#均匀分布
# x1=np.random.rand(10000)
# x2=np.random.uniform(0,10,100000)
# plt.figure(figsize=(20,8),dpi=100)
# plt.hist(x2, bins=10)
# plt.show()

# x3=np.random.rand(4,5)
# print(x3)
# x4=x3.reshape(5,4)   #返回一个新对象
# print(x4)
# x5=x3.reshape(-1,2)
# print(x5)
# x6=x3.resize((10,2))  #修改数组本身的形状
# print(x6)
# print(x3.T)  #转置
#
# x7= x3.astype(int)
# print(x7)
# x8=np.unique(x3)  #去重
# print(x8)


# score =np.random.randint(40,100,[10,5])
# test_score =score[6:,0:5]
# # print(test_score>60)
# test_score[test_score>60]=1
# print(test_score)
#
# print(np.all(test_score[0:2,:]>50))
# print(np.any(test_score[0:2,:]<50))
#
# temp=score[:4,:4]
# print(temp)
# temp1= np.where(temp>60,1,0)
# print(temp1)
#
# temp2 = np.where(np.logical_and(temp>60,temp<90),1,0)
# print(temp2)
#
# np.argmax(temp2) #获取索引
# np.argmin(temp2)
#
# np.dot(temp2,temp2)
# np.matmul(temp2,temp2)  #matmul不支持矩阵与标量的乘法，在矢量与矢量运算中，结果与dot一致

c1=np.array([[1,2,3],[4,5,6],[7,8,9]])
c2=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12],[13,14,15]])
print(c1+c2)