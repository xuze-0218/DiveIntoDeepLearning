import torch

# def numerical_lim(f, x, h):
#     return (f(x + h) - f(x)) / h
#
# def f(x):
#     return 3 * x ** 2 - 4 * x
#
# h = 0.1
# for i in range(5):
#     print(f'h={h:.5f}, numerical limit={numerical_lim(f, 1, h):.5f}')
#     h *= 0.1

# 一个标量函数关于向量X的梯度是向量，并且与X具有相同的形状。
x = torch.arange(4.0)
x.requires_grad_(True)  # 等价于x=torch.arange(4.0,requires_grad=True)
print(x.grad)

y = 2 * torch.dot(x, x)  # 得到24，是标量
print(y)
y.backward()
print(x.grad)

# 当y不是标量时，向量y关于向量x的导数的最自然解释是一个矩阵
# 对非标量调用backward需要传入一个gradient参数，该参数指定微分函数关于self的梯度。
x.grad.zero_()
y = x * x
# 等价于y.backward(torch.ones(len(x)))  # 本例只想求偏导数的和，所以传递一个1的梯度是合适的
y.sum().backward()
print(x.grad)

# 分离计算 :把原本的变量变成常量，切断梯度传递
x.grad.zero_()
y = x * x
u = y.detach()  #detach() 会返回一个和原张量数值完全相同，但不再参与梯度追踪的新张量：
z = u * x
z.sum().backward()
print(x.grad == u)
