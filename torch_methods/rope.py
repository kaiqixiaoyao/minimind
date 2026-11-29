import torch

# x = torch.tensor([1,2,3,4,5])
# y = torch.tensor([10,20,30,40,50])

# condition = x > 3

# #torch.where(condition, x, y) 根据条件选择元素，如果condition为True，则选择x中的元素，否则选择y中的元素。
# result = torch.where(condition, x, y)
# print(result)  # 输出: tensor([10, 20, 30, 4, 5])


# #torch.arange(start, end, step) 创建一个一维张量，包含从start到end（不包括end）之间的数，步长为step。
# t =torch.arange(0,10,2)
# print(t)  # 输出: tensor([0, 2, 4, 6, 8])

# t2 = torch.arange(5,0,-1)
# print(t2)  # 输出: tensor([5, 4, 3, 2, 1])

# #torch.outer(input, vec2) 计算两个一维张量的外积，返回一个二维张量，其中每个元素是输入张量中对应元素的乘积。
# v1 = torch.tensor([1, 2, 3])
# v2 = torch.tensor([4, 5, 6])
# result = torch.outer(v1, v2)  # 计算外积
# print(result)  

# #torch.cat(tensors, dim=0) 将多个张量沿指定维度连接起来，返回一个新的张量。所有输入张量必须具有相同的形状，除了在连接维度上的大小可以不同。
# t1 = torch.tensor([[1, 2, 3],[4, 5, 6]])
# t2 = torch.tensor([[4, 5, 6],[7, 8, 9]])
# result = torch.cat([t1, t2], dim=0)  # 连接两个张量
# print(result)  

# #torch.unsqueeze(input, dim) 在指定的维度上增加一个维度，返回一个新的张量。原始张量的形状保持不变，只是在指定的维度上增加了一个大小为1的维度。
# t1 = torch.tensor([1, 2, 3])
# t2 = t1.unsqueeze(0)  # 在第0个维度上增加一个维度
# print(t2)  # 输出: tensor([[1, 2, 3]])