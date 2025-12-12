import torch

# print(torch.__version__)
# x = torch.arange(0, 12)
# print(x)
# print(x.shape)
# print(x.numel())  # 数量
#
# x = x.reshape(3, 4)
# print(x)
#
# zeros = torch.zeros(2, 3, 4)
# torch.ones(3, 4)
# torch.rand(3, 4)  # 每个元素都服从均值为0、标准差为1的标准高斯分布
# print(zeros)

# 运算操作
# x = torch.tensor([1.0, 2, 4, 8])
# y = torch.tensor([2, 2, 2, 2])
# x + y, x - y, x * y, x / y, x ** y  # **运算符是求幂运算   每个元素都是按元素操作的结果
# X = torch.arange(12, dtype=torch.float32).reshape(3, 4)
# Y = torch.tensor([[2.0, 1, 4, 3], [1, 2, 3, 4], [4, 3, 2, 1]])
# a = torch.cat((X, Y), dim=0)  # 轴0 3+3
# b = torch.cat((X, Y), dim=1)  # 轴1 4+4
# print(a)
# print(b)
# print(X ==Y)


# 广播机制： 在不同形状的两个张量上执行按元素操作，通过适当复制元素来扩展一个或两个数组，以便在转换之后，两个张量具有相同的形状
#          大多数情况下，我们将沿着数组中长度为1的轴进行广播
a = torch.arange(3).reshape((3, 1))
b = torch.arange(2).reshape((1, 2))
print(a+b)

# 索引和切片
# X[-1], X[1:3]
# X[1, 2] = 9
# X[0:2, :] = 12 为多个元素赋值相同的值：访问第1行和第2行

# before= id(X)
# X+=Y   原地操作，操作结果能够放回原张量中
# after= id(X)
# print(before ==after)
# 节省内存
# 使用切片表示法将操作的结果分配给先前分配的数组： X[:] = X + Y或X += Y