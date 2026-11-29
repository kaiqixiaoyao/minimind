import torch
import torch.nn as nn

# #nn.dropout(p=0.5)表示在训练过程中以0.5的概率将输入张量中的元素置为0，从而防止过拟合。
# dropout_layer = nn.Dropout(p=0.5)

# t1=torch.Tensor([1,2,3])
# t2 = dropout_layer(t1)
# #Dropout层在训练模式下会随机将输入张量中的一部分元素置为0，并将剩余元素按比例缩放。
# print(t2)


# #nn.Linear(in_features=3, out_features=5,bias=True)表示一个线性变换层，将输入张量的特征维度从3映射到5，并且包含偏置项。
# #线性变化，对应的张量乘以一个w矩阵加上一个偏置向量b，公式为y=Wx+b
# layer = nn.Linear(in_features=3, out_features=5,bias=True)
# t1 = torch.Tensor([1,2,3])
# t2 = torch.Tensor([1,2,3])

# output2 = layer(t2)
# print(output2)

# #view()方法用于改变张量的形状，而不改变其数据。
# # 它返回一个新的张量，该张量与原始张量共享相同的数据，但具有不同的形状。
# t =torch.tensor([[1, 2, 3], [4, 5, 6]])
# t_view1=t.view(3, 2)
# print(t_view1)

# #transpose()方法用于交换张量的维度。它返回一个新的张量，该张量的维度顺序与原始张量不同。
# t1 = torch.tensor([[1, 2, 3], [4, 5, 6]])
# t1 = t1.transpose(0, 1)  # 转置操作，将行和列交换
# print(t1)


# #torch.triu()函数用于掩码计算
# x = torch.tensor([[1, 2, 3], [4, 5, 6],[7, 8, 9]])

# print(torch.triu(x))  # 输出下三角矩阵

# print(torch.triu(x,diagonal=1))  # 输出下三角矩阵

# #torch.reshape()与view()类似，但物理层次上不共享数据
# x = torch.arange(1,7)
# y = torch.reshape(x,(2,3))
# print(y)
# #使用-1自动推断
# z = torch.reshape(x,(3,-1))
# print(z)