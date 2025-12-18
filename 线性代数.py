import torch

# X = torch.tensor(inputs.to_numpy(), dtype=torch.float)
# y = torch.tensor(outputs.to_numpy(), dtype=torch.float)
# Y = torch.tensor(outputs.to_numpy())
#
# X.T  # 转置矩阵
#
# X = torch.arange(24).reshape(2, 3, 4)
#
# # 两个矩阵的按元素乘法称为Hadamard积
# A = torch.arange(20, dtype=torch.float32).reshape(5, 4)
# B = A.clone()  # 通过分配新内存，将A的一个副本分配给B
# print(A * B)
#
# # 张量乘以或加上一个标量不会改变张量的形状，其中张量的每个元素都将与标量相加或相乘
# a = 2
# a + X, (a * X).shape
# # 指定张量沿哪一个轴来通过求和降低维度
# A_sum_axis0 = A.sum(axis=0)  # 消去行的维度，从5行——>1行
# print(A)
# print(A_sum_axis0)
# print(A.mean(axis=0))
#
#
# # 非降维求和 :保持轴数不变
# sum_A = A.sum(axis=1, keepdims=True)
# print(sum_A)
#
# # 累积和
# A.cumsum(axis=0)

# 点积
# x = torch.arange(4, dtype=torch.float32)
# y = torch.arange(4, dtype=torch.float32)
# print(x*y)
# print(torch.dot(x, y))
# # 等价于
# print( torch.sum(x * y))

# 矩阵向量积运算torch.mv(A, x)
# 矩阵乘法 B = torch.ones(4, 3)  torch.mm(A, B)

x = torch.tensor([3.0, -4.0, 5.0])
l1_norm = torch.norm(x, p=1)  # |3| + |-4| + |5| = 12
l2_norm = torch.norm(x, p=2)  # sqrt（|3**2| + |-4|**2 + |5**2|）=sqrt（50）
print(f"L₁范数: {l1_norm.item()}")
print(f"L₁范数: {l2_norm.item()}")